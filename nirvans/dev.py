#!/usr/bin/env python3
"""
Nirvans Developer Suite - Modular Subsystem Runner.

Focus on and debug one side of the platform at a time without needing to run
the whole application stack.

Commands:
    python dev.py assistant   # Test & chat with the AI Assistant directly in terminal
    python dev.py mcq         # Test MCQ generation on sample text or custom documents
    python dev.py analytics   # Inspect competency scores, gaps, and learning pathways
    python dev.py llm         # Test Ollama GPU latency, tokens/sec, and status
    python dev.py test        # Run unit tests for one or all components
    python dev.py serve       # Run the full web platform with live terminal telemetry
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def print_help():
    print("""
===================================================================
   N I R V A N S   D E V E L O P E R   T O O L B O X
===================================================================

Run and debug individual subsystems in isolation:

  python dev.py assistant   - Chat with AI Assistant in terminal (Qwen / RAG)
  python dev.py mcq         - Generate MCQs from sample text or uploaded document
  python dev.py analytics   - Check competency profiling & skill gap calculations
  python dev.py llm         - Benchmark Ollama / GPU latency & tokens/second
  python dev.py test        - Run fast unit tests across all or single module
  python dev.py serve       - Start the full web platform on http://localhost:5000

Examples:
  python dev.py assistant "What should I learn next?"
  python dev.py mcq samples/sample_doc.txt --num 5
  python dev.py analytics --official 1
  python dev.py test TestAssessmentEngine
===================================================================
""")


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("--help", "-h", "help"):
        print_help()
        sys.exit(0)

    cmd = sys.argv[1].lower()
    extra_args = sys.argv[2:]

    if cmd == "assistant":
        target = os.path.join(HERE, "tools", "debug_assistant.py")
        sys.exit(subprocess.call([sys.executable, target] + extra_args))

    elif cmd == "mcq":
        target = os.path.join(HERE, "tools", "debug_mcq.py")
        sys.exit(subprocess.call([sys.executable, target] + extra_args))

    elif cmd in ("analytics", "gaps", "profiler"):
        target = os.path.join(HERE, "tools", "debug_analytics.py")
        sys.exit(subprocess.call([sys.executable, target] + extra_args))

    elif cmd in ("llm", "gpu", "ollama"):
        target = os.path.join(HERE, "tools", "debug_llm.py")
        sys.exit(subprocess.call([sys.executable, target] + extra_args))

    elif cmd == "test":
        test_file = os.path.join(HERE, "tests", "test_platform.py")
        if extra_args:
            # Run specific test class or method
            sys.exit(subprocess.call([sys.executable, "-m", "unittest", f"tests.test_platform.{extra_args[0]}"]))
        else:
            sys.exit(subprocess.call([sys.executable, "-m", "unittest", "discover", "-s", "tests"]))

    elif cmd in ("serve", "run", "web"):
        run_file = os.path.join(HERE, "run.py")
        sys.exit(subprocess.call([sys.executable, run_file] + extra_args))

    else:
        print(f"Unknown command: '{cmd}'")
        print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
