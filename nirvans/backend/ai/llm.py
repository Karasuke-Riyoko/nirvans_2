"""
Optional LLM provider abstraction.

The platform is designed so that *nothing breaks* when no LLM is configured: every
LLM-backed feature has a deterministic local NLP fallback. Set the environment
variables below to switch the intelligent assessment engine and the virtual assistant
from local generation to a hosted LLM.

    LLM_PROVIDER = openai | anthropic | gemini | none      (default: none)
    LLM_API_KEY  = <key>
    LLM_MODEL    = <model id>        (sensible per-provider default if unset)
    LLM_BASE_URL = <override>        (for a departmental / on-prem gateway, e.g. Bhashini
                                      or an internally hosted open-weights model)

Only the Python standard library is used for transport, so there is no extra dependency
and no vendor SDK to keep updated.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

def _load_env_file():
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    candidates = [
        os.path.join(root, ".env"),
        os.path.join(os.path.dirname(root), ".env"),
        os.path.join(os.getcwd(), ".env"),
    ]
    for env_path in candidates:
        if os.path.isfile(env_path):
            try:
                with open(env_path, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#") and "=" in line:
                            k, v = line.split("=", 1)
                            k, v = k.strip(), v.strip().strip("'\"")
                            if k and k not in os.environ:
                                os.environ[k] = v
            except Exception:
                pass

_load_env_file()

_DEFAULT_MODELS = {
    "openai": "gpt-4o-mini",
    "anthropic": "claude-3-5-haiku-20241022",
    "gemini": "gemini-flash-latest",
    "ollama": "phi4-mini:latest",
}


def _detect_ollama_model() -> str:
    env_m = (os.environ.get("LLM_MODEL") or "").strip()
    if env_m and not any(x in env_m.lower() for x in ("gemini", "gpt", "claude")):
        return env_m
    try:
        req = urllib.request.Request("http://localhost:11434/api/tags", method="GET")
        with urllib.request.urlopen(req, timeout=1.2) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            installed = [m.get("name", "") for m in data.get("models", [])]
            # Prioritize ultra-fast 2-4B models that fit 100% in VRAM for sub-3s latency
            for fast in ("phi4-mini:latest", "phi4-mini", "qwen2.5:3b", "llama3.2:3b", "qwen2.5:1.5b"):
                for inst in installed:
                    if fast.lower() in inst.lower():
                        return inst
            # Fallback to 7B models if installed
            for standard in ("qwen2.5:7b", "qwen2.5-coder:7b", "mistral:7b"):
                for inst in installed:
                    if standard.lower() in inst.lower():
                        return inst
            if installed:
                return installed[0]
    except Exception:
        pass
    return "phi4-mini:latest"


def _check_ollama_alive(base_url: str = "http://localhost:11434") -> bool:
    try:
        req = urllib.request.Request(base_url, method="GET")
        with urllib.request.urlopen(req, timeout=1.5) as resp:
            return resp.status == 200
    except Exception:
        return False


def provider() -> str:
    p = (os.environ.get("LLM_PROVIDER") or "").strip().lower()
    if p in ("openai", "anthropic", "gemini", "ollama"):
        return p
    if p == "none":
        return "none"
    # Auto-detection: If Ollama is running locally, default to it
    if _check_ollama_alive():
        return "ollama"
    return "none"


def api_key() -> str:
    return (os.environ.get("LLM_API_KEY") or "").strip()


def model() -> str:
    p = provider()
    if p == "ollama":
        return _detect_ollama_model()
    m = (os.environ.get("LLM_MODEL") or "").strip()
    if m:
        # If the environment LLM_MODEL belongs to a different provider family, fall back to provider default
        if p == "gemini" and any(x in m.lower() for x in ("qwen", "gpt", "claude", "llama", "phi")):
            return _DEFAULT_MODELS.get("gemini", "gemini-flash-latest")
        if p in ("openai", "anthropic") and any(x in m.lower() for x in ("gemini", "qwen", "llama", "phi")):
            return _DEFAULT_MODELS.get(p, "")
        return m
    return _DEFAULT_MODELS.get(p, "")


def available() -> bool:
    p = provider()
    if p == "ollama":
        return True
    return p in _DEFAULT_MODELS and bool(api_key())


def status() -> dict:
    p = provider()
    avail = available()
    mdl = model()
    return {
        "enabled": avail,
        "provider": p if avail else "local-nlp",
        "model": mdl if avail else "tfidf-lsa + rule-based NLG",
        "note": ("Google Gemini Flash cloud active (~1.5-2s response time)." if p == "gemini" and avail else
                 f"Local Ollama ({mdl}) active on GPU (~3-5s response time)." if p == "ollama" and avail else
                 "Hosted LLM configured." if avail else
                 "Deterministic local NLP engine active (Instant <0.2s, 100% offline)."),
    }


def _post(url, payload, headers, timeout=45):
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", **headers}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        if err.code in (500, 502, 503, 504):
            # Transient service overload on cloud endpoints — retry once after 1s
            import time
            time.sleep(1.0)
            req2 = urllib.request.Request(
                url, data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json", **headers}, method="POST")
            with urllib.request.urlopen(req2, timeout=timeout) as resp2:
                return json.loads(resp2.read().decode("utf-8"))
        raise


def prewarm() -> bool:
    """Pre-load model weights into GPU VRAM with indefinite keep-alive."""
    if provider() == "ollama":
        try:
            base = os.environ.get("LLM_BASE_URL", "http://localhost:11434")
            native_base = base.replace("/v1", "").rstrip("/")
            url = native_base + "/api/generate"
            payload = {"model": model(), "keep_alive": -1}
            req = urllib.request.Request(
                url,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                if resp.status == 200:
                    print(f">> [LLM ENGINE] Pre-warmed {model()} into GPU VRAM (keep_alive: locked).")
                    return True
        except Exception as e:
            print(f">> [LLM ENGINE] Pre-warm notice: {e}")
    return False


def complete(prompt: str, system: str = "", max_tokens: int = 1800,
             temperature: float = 0.3) -> str:
    """Return model text, or raise RuntimeError. Callers must have a fallback."""
    if not available():
        raise RuntimeError("No LLM provider configured")

    p, key, mdl = provider(), api_key(), model()
    base = os.environ.get("LLM_BASE_URL")

    try:
        if p == "ollama":
            url = (base or "http://localhost:11434/v1") + "/chat/completions"
            msgs = ([{"role": "system", "content": system}] if system else []) + \
                   [{"role": "user", "content": prompt}]
            payload = {
                "model": mdl,
                "messages": msgs,
                "max_tokens": max_tokens,
                "temperature": temperature,
                "keep_alive": -1,
            }
            req_timeout = max(180, int(max_tokens / 15))
            data = _post(url, payload,
                         {"Authorization": "Bearer ollama"}, timeout=req_timeout)
            return data["choices"][0]["message"]["content"]

        if p == "openai":
            url = (base or "https://api.openai.com/v1") + "/chat/completions"
            msgs = ([{"role": "system", "content": system}] if system else []) + \
                   [{"role": "user", "content": prompt}]
            data = _post(url, {"model": mdl, "messages": msgs,
                               "max_tokens": max_tokens, "temperature": temperature},
                         {"Authorization": f"Bearer {key}"})
            return data["choices"][0]["message"]["content"]

        if p == "anthropic":
            url = (base or "https://api.anthropic.com/v1") + "/messages"
            payload = {"model": mdl, "max_tokens": max_tokens,
                       "temperature": temperature,
                       "messages": [{"role": "user", "content": prompt}]}
            if system:
                payload["system"] = system
            data = _post(url, payload,
                         {"x-api-key": key, "anthropic-version": "2023-06-01"})
            return "".join(b.get("text", "") for b in data.get("content", []))

        if p == "gemini":
            url = ((base or "https://generativelanguage.googleapis.com/v1beta")
                   + f"/models/{mdl}:generateContent?key={key}")
            gen_cfg = {"maxOutputTokens": max_tokens, "temperature": temperature}
            # thinkingLevel only exists on Gemini 3+; 2.x models reject it with HTTP 400.
            if not any(old in mdl.lower() for old in ("gemini-1", "gemini-2")):
                gen_cfg["thinkingConfig"] = {"thinkingLevel": "low"}
            payload = {"contents": [{"parts": [{"text": (system + "\n\n" + prompt).strip()}]}],
                       "generationConfig": gen_cfg}
            data = _post(url, payload, {}, timeout=15)
            candidates = data.get("candidates", [])
            if candidates:
                parts = candidates[0].get("content", {}).get("parts", [])
                if parts and "text" in parts[0]:
                    return parts[0]["text"]
            raise RuntimeError(f"Gemini empty response: {candidates}")

    except (urllib.error.URLError, KeyError, IndexError, TimeoutError, OSError, Exception) as exc:
        # Automatic Fail-Safe: If Cloud LLM failed due to network/timeout/429 quota, try local Ollama if available
        if p != "ollama" and _check_ollama_alive():
            try:
                target_model = _detect_ollama_model()
                print(f">> [FAIL-SAFE CASCADE] {p} call failed ({exc}). Cascading to local Ollama ({target_model})...")
                url = (base or "http://localhost:11434/v1") + "/chat/completions"
                msgs = ([{"role": "system", "content": system}] if system else []) + \
                       [{"role": "user", "content": prompt}]
                payload = {
                    "model": target_model,
                    "messages": msgs,
                    "max_tokens": max_tokens,
                    "temperature": temperature,
                    "keep_alive": -1,
                }
                data = _post(url, payload, {"Authorization": "Bearer ollama"}, timeout=60)
                return data["choices"][0]["message"]["content"]
            except Exception as e2:
                print(f">> [FAIL-SAFE CASCADE] Local Ollama fallback also unavailable ({e2}).")
        raise RuntimeError(f"LLM call failed: {exc}") from exc

    raise RuntimeError(f"Unsupported provider {p!r}")


def complete_json(prompt: str, system: str = "", **kw):
    """Call the model and parse the first JSON object/array in the reply, with robust truncation recovery."""
    text = complete(prompt, system=system, **kw).strip()

    # Strip markdown code fences if model enclosed response in ```json ... ```
    if "```" in text:
        # Extract content between first ``` and last ```
        first_fence = text.find("```")
        # Skip optional language identifier like ```json
        content_start = text.find("\n", first_fence)
        if content_start != -1:
            last_fence = text.rfind("```")
            if last_fence > content_start:
                text = text[content_start + 1:last_fence].strip()
            else:
                text = text[content_start + 1:].strip()

    start = min([i for i in (text.find("["), text.find("{")) if i >= 0] or [-1])
    if start < 0:
        raise RuntimeError("No JSON found in model reply")
    end = max(text.rfind("]"), text.rfind("}"))

    # Attempt 1: Direct slice parsing
    if end > start:
        try:
            return json.loads(text[start:end + 1])
        except Exception:
            pass

    # Attempt 2: If an array was truncated mid-generation, salvage all complete objects
    if text[start] == "[":
        last_brace = text.rfind("}")
        if last_brace > start:
            salvage_text = text[start:last_brace + 1] + "]"
            try:
                salvaged = json.loads(salvage_text)
                if isinstance(salvaged, list) and len(salvaged) > 0:
                    return salvaged
            except Exception:
                pass

    # Fallback to final attempt to surface original error
    return json.loads(text[start:end + 1] if end > start else text[start:])

