#!/usr/bin/env python3
"""
Nirvans — entry point.

    python run.py                 # start the server (seeds the database on first run)
    python run.py --reseed        # rebuild the demo workforce from scratch
    python run.py --port 8080     # pin a specific port
    python run.py --host 0.0.0.0  # expose on the LAN (for demoing from a phone)

Then open the URL printed in the terminal.

This file deliberately does its own dependency and port checks and prints a plain
instruction when something is missing, rather than showing a raw traceback. On demo
day the person running it should never have to read a stack trace.
"""

import argparse
import os
import socket
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def _die(title, *lines):
    print("\n  " + title)
    print("  " + "-" * max(len(title), 58))
    for line in lines:
        print("  " + line)
    print()
    sys.exit(1)


# ---------------------------------------------------------------- preflight

if sys.version_info < (3, 9):
    _die("Python 3.9 or newer is required.",
         f"You are running Python {sys.version.split()[0]} from {sys.executable}.",
         "",
         "On many machines 'python' is an old Python 2 or 3.8. Try:",
         "    python3 run.py")

_MISSING = []
for module, package in (("flask", "Flask"), ("sklearn", "scikit-learn"), ("numpy", "numpy")):
    try:
        __import__(module)
    except ImportError:
        _MISSING.append(package)

if _MISSING:
    _die("Missing dependencies: " + ", ".join(_MISSING),
         "Install them with:",
         "",
         f"    {os.path.basename(sys.executable)} -m pip install -r requirements.txt",
         "",
         "If that fails with a 'externally-managed-environment' error, either use a",
         "virtual environment:",
         "",
         "    python3 -m venv .venv",
         "    source .venv/bin/activate        (Windows: .venv\\Scripts\\activate)",
         "    pip install -r requirements.txt",
         "    python run.py",
         "",
         "or add --break-system-packages to the pip command.")

from backend import db                      # noqa: E402
from backend.app import create_app          # noqa: E402
from backend.data.seed import seed          # noqa: E402


# Chrome and Firefox refuse to load pages on these ports (ERR_UNSAFE_PORT), so never
# fall forward onto one - the server would start and the browser would still show nothing.
_UNSAFE_PORTS = {
    1, 7, 9, 11, 13, 15, 17, 19, 20, 21, 22, 23, 25, 37, 42, 43, 53, 69, 77, 79, 87, 95,
    101, 102, 103, 104, 109, 110, 111, 113, 115, 117, 119, 123, 135, 137, 139, 143, 161,
    179, 389, 427, 465, 512, 513, 514, 515, 526, 530, 531, 532, 540, 548, 554, 556, 563,
    587, 601, 636, 989, 990, 993, 995, 1719, 1720, 1723, 2049, 3659, 4045, 4190, 5060,
    5061, 6000, 6566, 6665, 6666, 6667, 6668, 6669, 6679, 6697, 10080,
}


def _port_is_free(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            s.bind((host, port))
            return True
        except OSError:
            return False


def _pick_port(host, wanted, explicit):
    """macOS hands port 5000 to AirPlay Receiver, so fall forward unless pinned."""
    if _port_is_free(host, wanted):
        return wanted
    if explicit:
        _die(f"Port {wanted} is already in use.",
             "Something else is listening there. Either stop it, or pick another port:",
             "",
             f"    python run.py --port {wanted + 1}",
             "",
             "On macOS, port 5000 belongs to AirPlay Receiver by default",
             "(System Settings → General → AirDrop & Handoff → AirPlay Receiver).")
    for candidate in range(wanted + 1, wanted + 12):
        if candidate in _UNSAFE_PORTS:
            continue          # the server would bind, but browsers would refuse to load it
        if _port_is_free(host, candidate):
            print(f"  Port {wanted} was busy — using {candidate} instead.")
            return candidate
    _die(f"No free port found between {wanted} and {wanted + 11}.",
         "Pass one explicitly, e.g.  python run.py --port 8080")


def _get_local_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        try:
            return socket.gethostbyname(socket.gethostname())
        except Exception:
            return "127.0.0.1"


def _check_internet(timeout: float = 1.2) -> bool:
    """Fast check for internet connectivity via DNS/HTTPS."""
    for host, port in [("8.8.8.8", 53), ("1.1.1.1", 53)]:
        try:
            with socket.create_connection((host, port), timeout=timeout):
                return True
        except (OSError, socket.timeout):
            continue
    try:
        import urllib.request
        with urllib.request.urlopen("https://www.google.com", timeout=timeout) as resp:
            return resp.status == 200
    except Exception:
        return False


def _read_saved_engine() -> str:
    for p in [os.path.join(HERE, ".last_engine"), os.path.join(os.path.dirname(HERE), ".last_engine")]:
        if os.path.exists(p):
            try:
                with open(p, "r", encoding="utf-8") as f:
                    val = f.read().strip()
                    if val in ("gemini", "ollama", "none", "local"):
                        return "none" if val == "local" else val
            except Exception:
                pass
    return "gemini" if _check_internet(timeout=0.8) else "none"


def _write_saved_engine(engine: str):
    for p in [os.path.join(HERE, ".last_engine"), os.path.join(os.path.dirname(HERE), ".last_engine")]:
        try:
            with open(p, "w", encoding="utf-8") as f:
                f.write(engine + "\n")
        except Exception:
            pass


def _launch_ollama_if_needed():
    """If Ollama is selected but not responding, attempt to start background server."""
    from backend.ai import llm
    if llm._check_ollama_alive():
        return
    import subprocess
    ollama_path = os.path.expandvars(r"%LOCALAPPDATA%\Programs\Ollama\ollama.exe")
    exe = ollama_path if os.path.exists(ollama_path) else "ollama"
    try:
        print("  [*] Starting background Ollama server...")
        subprocess.Popen([exe, "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        import time
        for _ in range(6):
            time.sleep(0.5)
            if llm._check_ollama_alive():
                print("  [✓] Ollama server is online and ready.")
                break
    except Exception as e:
        print(f"  [!] Note: Could not auto-launch Ollama ({e}). Ensure 'ollama serve' is running.")


def _auto_open_browser(port: int):
    """Open browser automatically after short delay once server starts."""
    import threading, time, webbrowser
    def _open():
        time.sleep(1.5)
        try:
            webbrowser.open(f"http://localhost:{port}")
        except Exception:
            pass
    threading.Thread(target=_open, daemon=True).start()


def _preflight_engine_selection(force_engine: str | None = None, no_prompt: bool = False):
    """
    Check network access and prompt upfront for AI generation engine choice:
    Cloud AI (Gemini Flash, ~1.5-2.5s) vs Local LLM (Ollama, ~3-5s) vs Local NLP (<0.2s instant).
    Persists preference to .last_engine so hitting Enter starts straight up next time.
    """
    if force_engine:
        eng = "none" if force_engine in ("none", "local", "nlp") else force_engine
        os.environ["LLM_PROVIDER"] = eng
        _write_saved_engine(eng)
        if eng == "ollama":
            _launch_ollama_if_needed()
        print(f"  AI Engine set via CLI: {eng}")
        return

    saved = _read_saved_engine()
    is_interactive = sys.stdin is not None and sys.stdin.isatty() and not no_prompt

    labels = {
        "gemini": "Cloud AI (Google Gemini Flash) [Online]",
        "ollama": "Local LLM (Ollama GPU) [Offline]",
        "none": "Local NLP Pipeline (Instant) [Offline]",
    }
    saved_label = labels.get(saved, labels["gemini"])

    if not is_interactive:
        os.environ["LLM_PROVIDER"] = saved
        if saved == "ollama":
            _launch_ollama_if_needed()
        print(f"  [Engine] {saved_label}")
        return

    print("\n" + "=" * 70)
    print("  N I R V A N A   -   A I   S K I L L   I N T E L L I G E N C E")
    print("  Ministry of Statistics & Programme Implementation (Team Nirvans)")
    print("=" * 70)
    print(f"\n  Saved AI Engine : {saved_label}\n")
    print("  Choose Engine for this session:")
    print("    [1] Cloud AI (Google Gemini Flash)  ~1.5-2.5s (Recommended, Fast)")
    print("    [2] Local LLM (Ollama GPU)          ~3-5s     (100% Offline, GPU)")
    print("    [3] Local NLP (Rule-Based Engine)   <0.2s     (100% Offline, Instant)")
    print(f"    [Enter] Keep saved engine ({saved}) and launch straight\n")

    try:
        raw_choice = input("  Choice [1/2/3 or Enter]: ").strip()
    except (EOFError, KeyboardInterrupt):
        raw_choice = ""

    if raw_choice == "1":
        selected = "gemini"
    elif raw_choice == "2":
        selected = "ollama"
    elif raw_choice == "3":
        selected = "none"
    else:
        selected = saved

    _write_saved_engine(selected)
    os.environ["LLM_PROVIDER"] = selected

    if selected == "ollama":
        print("\n  Selected: Local LLM (Ollama GPU) [~3-5s GPU]")
        _launch_ollama_if_needed()
    elif selected == "none":
        print("\n  Selected: Local NLP Pipeline (Rule-based, instant) [<0.2s]")
    else:
        print("\n  Selected: Cloud AI (Google Gemini Flash) [~1.5-2.5s]")

    print("  Automatic fail-safe cascade active: Cloud AI -> Local LLM -> Local NLP.\n")



def _generate_wifi_qr(url: str):
    """Generate dynamic QR code for Wi-Fi mobile testing."""
    try:
        import qrcode
        qr = qrcode.QRCode(box_size=8, border=2)
        qr.add_data(url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="#0b162c", back_color="white")
        parent_dir = os.path.dirname(HERE)
        img.save(os.path.join(parent_dir, "WIFI_QR_CODE.png"))
        img.save(os.path.join(HERE, "WIFI_QR_CODE.png"))
        fe_dir = os.path.join(HERE, "frontend")
        if os.path.exists(fe_dir):
            img.save(os.path.join(fe_dir, "wifi_qr.png"))
        return True
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser(description="Nirvana — AI Skill Intelligence Platform (by Team Nirvans)")
    ap.add_argument("--host", default="0.0.0.0")
    ap.add_argument("--port", type=int, default=int(os.environ.get("PORT", 5000)))
    ap.add_argument("--reseed", action="store_true", help="wipe and rebuild the demo data")
    ap.add_argument("--officials", type=int, default=72)
    ap.add_argument("--seed-only", action="store_true", help="seed database and exit immediately")
    ap.add_argument("--engine", choices=["gemini", "ollama", "none", "local"], default=None,
                    help="force AI engine (gemini, ollama, or none/local)")
    ap.add_argument("--no-prompt", action="store_true", help="skip interactive pre-flight engine prompt")
    ap.add_argument("--no-browser", action="store_true", help="do not auto-open browser on startup")
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args()

    explicit_port = ("--port" in sys.argv or "-p" in sys.argv or "PORT" in os.environ)

    try:
        db.init_db()
    except Exception as exc:
        _die("Could not open the database.",
             str(exc), "",
             f"Check that this folder is writable: {os.path.join(HERE, 'instance')}")

    if args.reseed:
        seed(args.officials, reset=True)
    elif db.query("SELECT COUNT(*) n FROM officials", one=True)["n"] == 0:
        print("  Empty database — seeding the demo workforce (takes a few seconds)…")
        seed(args.officials)

    if args.seed_only:
        print("  Database initialization & seeding complete.")
        return

    _preflight_engine_selection(force_engine=args.engine, no_prompt=args.no_prompt)

    app = create_app()
    port = _pick_port(args.host, args.port, explicit_port)
    shown = "localhost" if args.host in ("127.0.0.1", "0.0.0.0") else args.host

    from backend.ai import llm
    st = llm.status()

    local_ip = _get_local_ip()
    print("\n  Nirvana  |  AI Skill Intelligence & Learning Platform (by Team Nirvans)")
    print("  " + "-" * 62)
    if args.host == "0.0.0.0":
        print(f"  Open (Laptop)  http://localhost:{port}  (Hold Ctrl + Click to open)")
        if local_ip != "127.0.0.1":
            wifi_url = f"http://{local_ip}:{port}"
            print(f"  Open (Wi-Fi)   {wifi_url}  (Hold Ctrl + Click or scan QR below)")
            if _generate_wifi_qr(wifi_url):
                print("  QR Code Image  Saved to WIFI_QR_CODE.png (Double-click Show_WiFi_QR.bat)")
    else:
        print(f"  Open           http://{shown}:{port}  (Hold Ctrl + Click to open)")
        if local_ip != "127.0.0.1" and shown == "localhost":
            print(f"  LAN Access     Pass '--host 0.0.0.0' to open on http://{local_ip}:{port}")
    print(f"  Active AI      {st.get('provider', 'none')} ({st.get('model', 'local')})")
    print(f"  Engine Mode    {st.get('note', '')}")
    print("  Learner        Riyoko Karasuke (learner@mospi.gov.in / learner123)")
    print("  Admin          Saksham Mittal  (admin@mospi.gov.in  / admin123)")
    print("  Stop           Ctrl+C")
    print("  " + "-" * 62 + "\n")

    if not args.no_browser and os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        _auto_open_browser(port)

    try:
        app.run(host=args.host, port=port, debug=args.debug, threaded=True)
    except KeyboardInterrupt:
        print("\n  Stopped.\n")


if __name__ == "__main__":
    main()
