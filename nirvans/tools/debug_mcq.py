#!/usr/bin/env python3
"""
Standalone Debug Harness for the AI Assessment & MCQ Generator.

Test document text extraction, MCQ generation with local Qwen/Ollama or local NLP,
psychometric distractor validity, and competency mapping - directly from terminal.

Usage:
    python tools/debug_mcq.py                      # test on default statistics sample
    python tools/debug_mcq.py path/to/document.pdf # test on custom PDF/DOCX
    python tools/debug_mcq.py --num 5 --diff Hard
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

from backend.ai import llm, mcq


DEFAULT_SAMPLE = """
Sampling is the process of selecting a subset of units from a population in order to
estimate characteristics of the whole population. A sampling frame is the list of all units
in the population from which the sample is drawn. Stratification is the division of the
population into homogeneous subgroups called strata before selection. The design weight is
the reciprocal of the probability of selection and is used to raise sample observations to
population totals. Non-response bias arises when the units that do not respond differ
systematically from those that do. The margin of error of an estimate is typically reported
at the 95 per cent confidence level. Calibration is a weighting adjustment that forces the
weighted sample totals to match known population totals from an external source. Imputation
is the replacement of a missing value with a substitute value derived from other
observations. Data editing is the process of detecting and correcting errors in collected
data before estimation.
"""


def main():
    parser = argparse.ArgumentParser(description="Nirvans AI MCQ Generator Debugger")
    parser.add_argument("file", nargs="?", help="Path to PDF, DOCX, PPTX, or TXT file")
    parser.add_argument("--num", "-n", type=int, default=3, help="Number of questions to generate (default: 3)")
    parser.add_argument("--diff", "-d", default="Medium", choices=["Easy", "Medium", "Hard"], help="Difficulty")
    parser.add_argument("--no-llm", action="store_true", help="Force deterministic local NLP generation")
    args = parser.parse_args()

    print("\n--- Nirvans AI Assessment Engine Debugger ---")
    st = llm.status()
    print(f"LLM Status: {st['provider']} ({st['model']}) - {'ENABLED' if st['enabled'] else 'DISABLED'}")

    if args.file and os.path.exists(args.file):
        print(f"[*] Reading input file: {args.file}")
        with open(args.file, "rb") as f:
            raw = f.read()
        text, how = mcq.extract_text(raw, os.path.basename(args.file))
        print(f"[*] Extracted {len(text)} characters using parser: {how}")
    else:
        text = DEFAULT_SAMPLE.strip()
        print("[*] Using built-in Official Statistics text sample")

    print(f"[*] Generating {args.num} {args.diff} questions (use_llm={not args.no_llm})...\n")

    t0 = time.time()
    result = mcq.generate_questions(text, n=args.num, difficulty=args.diff, use_llm=not args.no_llm)
    elapsed = time.time() - t0

    print(f"{'='*70}")
    print(f"GENERATION COMPLETE in {elapsed:.2f}s | Engine: {result.get('engine')}")
    if result.get("warning"):
        print(f"Warning: {result.get('warning')}")
    print(f"{'='*70}\n")

    questions = result.get("questions", [])
    for i, q in enumerate(questions, 1):
        print(f"Question {i} [{q.get('difficulty')}]: {q.get('stem')}")
        for idx, opt in enumerate(q.get("options", [])):
            marker = "(* Correct)" if idx == q.get("answer_index") else "          "
            print(f"   [{chr(65+idx)}] {opt:<35} {marker}")
        print(f"\n   Explanation: {q.get('explanation')}")
        comps = q.get("competencies", [])
        if comps:
            print(f"   Tagged Competencies: {', '.join([c.get('name', c.get('id', '')) for c in comps])}")
        print(f"{'-'*70}")


if __name__ == "__main__":
    main()
