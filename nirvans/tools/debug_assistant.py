#!/usr/bin/env python3
"""
Standalone Debug Harness for the AI Learning Assistant.

Test the AI Assistant, RAG retrieval, intent classification, and local LLM
generation directly in your terminal in seconds - without launching the web server
or opening a browser.

Usage:
    python tools/debug_assistant.py
    python tools/debug_assistant.py "Find courses on machine learning for statistics"
    python tools/debug_assistant.py --interactive
"""

import os
import sys
import time

# Ensure repository root is on sys.path
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from backend.ai import llm
from backend.ai.assistant import Assistant, classify


MOCK_OFFICER_CONTEXT = {
    "name": "Riyoko Karasuke",
    "role_name": "Senior Statistical Officer (SSO)",
    "department": "National Statistical Office (NSO) - Survey Design & Research Division",
    "role_readiness": 72.0,
    "promotion_readiness": 65.0,
    "next_roles": [{"id": "ROLE-AD", "name": "Assistant Director (Statistics)"}],
    "top_gaps": [
        {"competency": "Machine Learning for Official Statistics", "current_level": 1.2, "target_level": 3, "severity": "critical"},
        {"competency": "Small Area Estimation", "current_level": 1.5, "target_level": 3, "severity": "high"},
        {"competency": "DPDP Act & Data Governance", "current_level": 1.0, "target_level": 2, "severity": "moderate"},
    ],
    "path_courses": [
        {"course_id": "IGOT-ST-103", "reason": "Bridges core survey sampling gap"},
        {"course_id": "TPAC-02", "reason": "Refresher on raising factors and estimation"},
    ],
    "completed_count": 3,
    "learning_hours": 18.5,
}


def run_query(assistant: Assistant, query: str, history=None):
    print(f"\n{'='*65}")
    print(f"QUERY: \"{query}\"")
    print(f"{'='*65}")

    t0 = time.time()
    intent = classify(query)
    facts = assistant.retrieve(query, MOCK_OFFICER_CONTEXT)
    t_retrieval = time.time() - t0

    print(f"[*] Detected Intent   : {intent}")
    print(f"[*] Retrieval Latency : {t_retrieval*1000:.1f} ms")
    print(f"[*] Retrieved Courses : {[c['id'] + ': ' + c['title'][:30] for c in facts.get('courses', [])]}")
    print(f"[*] Retrieved Comps   : {[c['id'] + ': ' + c['name'] for c in facts.get('competencies', [])]}")

    t1 = time.time()
    out = assistant.answer(query, MOCK_OFFICER_CONTEXT, history=history)
    t_gen = time.time() - t1

    print(f"[*] Engine Used       : {out.get('engine')}")
    print(f"[*] Generation Time   : {t_gen:.2f} s")
    print(f"{'-'*65}")
    print("REPLY:")
    print(out.get("reply", ""))
    print(f"{'='*65}\n")

    return out


def main():
    print("\n--- Nirvans AI Assistant Debug Harness ---")
    st = llm.status()
    print(f"LLM Status: {st['provider']} ({st['model']}) - {'ENABLED' if st['enabled'] else 'DISABLED (using local NLP)'}")
    print(f"Note: {st['note']}\n")

    assistant = Assistant()

    # If argument passed, run single query
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:
        run_query(assistant, " ".join(args))
        return

    # Default interactive chat loop
    history = []
    print("Type your questions below. Type 'exit' or 'quit' to stop.\n")
    queries = [
        "What should I learn next?",
        "ye esi mulakato me jindagi ki yaadon me",
    ]

    interactive = "--interactive" in sys.argv or "-i" in sys.argv or sys.stdin.isatty()

    if not interactive:
        for q in queries:
            out = run_query(assistant, q, history)
            history.append({"role": "User", "content": q})
            history.append({"role": "Assistant", "content": out.get("reply", "")})
        return

    while True:
        try:
            q = input("Officer > ").strip()
            if not q or q.lower() in ("exit", "quit", "q"):
                print("Exiting assistant debug.")
                break
            out = run_query(assistant, q, history)
            history.append({"role": "User", "content": q})
            history.append({"role": "Assistant", "content": out.get("reply", "")})
        except (KeyboardInterrupt, EOFError):
            print("\nStopped.")
            break


if __name__ == "__main__":
    main()
