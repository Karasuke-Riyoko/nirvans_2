#!/usr/bin/env python3
"""
Standalone Debug Harness for the LLM Provider and Local GPU.

Quickly inspect Ollama status, verify GPU VRAM acceleration, test prompt latency,
and benchmark token generation throughput (tokens/sec).

Usage:
    python tools/debug_llm.py
    python tools/debug_llm.py --prompt "Explain the Fay-Herriot small area estimation model in 3 sentences."
"""

import argparse
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from backend.ai import llm


def main():
    parser = argparse.ArgumentParser(description="Nirvans LLM & GPU Diagnostics")
    parser.add_argument("--prompt", "-p", default="Say hello, identify your model architecture, and confirm local GPU execution.", help="Test prompt")
    parser.add_argument("--tokens", "-t", type=int, default=150, help="Max output tokens")
    args = parser.parse_args()

    print("\n--- Nirvans LLM Provider & GPU Benchmark ---")
    st = llm.status()
    print(f"Provider : {st['provider']}")
    print(f"Model    : {st['model']}")
    print(f"Status   : {'Active' if st['enabled'] else 'Inactive (falling back to local NLP)'}")
    print(f"Note     : {st['note']}\n")

    if not llm.available():
        print("[!] No LLM is currently available.")
        print("    To enable Ollama, ensure it is running (`ollama serve`).")
        print("    To enable Cloud LLMs, set LLM_PROVIDER and LLM_API_KEY.\n")
        return

    print(f"[*] Sending test prompt ({args.tokens} max tokens):")
    print(f"    \"{args.prompt}\"\n")

    t0 = time.time()
    try:
        reply = llm.complete(args.prompt, max_tokens=args.tokens, temperature=0.5)
        elapsed = time.time() - t0
        approx_tokens = len(reply.split()) * 1.33

        print(f"{'='*65}")
        print("REPLY:")
        print(reply.strip())
        print(f"{'='*65}")
        print(f"[*] Latency       : {elapsed:.2f} seconds")
        print(f"[*] Approx Tokens : {int(approx_tokens)}")
        if elapsed > 0:
            print(f"[*] Throughput    : ~{approx_tokens/elapsed:.1f} tokens/second")
        print(f"{'='*65}\n")
    except Exception as e:
        print(f"[ERROR] LLM generation failed: {e}")


if __name__ == "__main__":
    main()
