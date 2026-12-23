#!/usr/bin/env python3
"""
Standalone Debug Harness for Competency Profiling, Skill-Gaps & Learning Path.

Inspect how an official's competencies are inferred from their service particulars,
how their skill gaps against their role framework are calculated, and how their
learning path is sequenced - completely in isolation.

Usage:
    python tools/debug_analytics.py              # analyze default learner (Riyoko Karasuke)
    python tools/debug_analytics.py --official 2 # analyze specific official ID
    python tools/debug_analytics.py --roles      # list all 12 MoSPI roles
"""

import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from backend import db
from backend.ai.gap import analyse
from backend.ai.profiler import CompetencyProfiler, overall_score
from backend.ai.recommender import build_learning_path, score_courses
from backend.data.courses import COURSE_BY_ID
from backend.data.roles import ROLES, ROLE_BY_ID


def inspect_official(off):
    payload = db.official_payload(off)
    role_name = ROLE_BY_ID.get(off.get('role_id'), {}).get('name') or off.get('designation', '')
    print(f"\n{'='*75}")
    print(f"OFFICIAL: {off['name']} (ID: {off['id']})")
    print(f"Cadre / Role: {role_name} ({off.get('role_id')})")
    print(f"Department  : {off['department']}")
    print(f"Experience  : {off['years_experience']} yrs total | {off['years_in_role']} yrs in role")
    print(f"Education   : {off['qualification']} ({off.get('specialisation', 'General')})")
    print(f"{'='*75}\n")

    profiler = CompetencyProfiler()
    profile = profiler.build(payload)

    from backend.data.competencies import COMPETENCY_BY_ID

    # 1. Competency scores summary
    print("[1] INFERRED COMPETENCY RATINGS (Top 4 & Lowest 4):")
    sorted_comps = sorted(profile.items(), key=lambda kv: kv[1]["level"], reverse=True)
    for cid, data in sorted_comps[:4]:
        cinfo = COMPETENCY_BY_ID.get(cid, {})
        print(f"    + {cinfo.get('name', cid):<42} : Level {data['level']:.2f} ({cinfo.get('domain')}, conf: {data['confidence']:.2f})")
    print("    ...")
    for cid, data in sorted_comps[-4:]:
        cinfo = COMPETENCY_BY_ID.get(cid, {})
        print(f"    - {cinfo.get('name', cid):<42} : Level {data['level']:.2f} ({cinfo.get('domain')}, conf: {data['confidence']:.2f})")

    # 2. Gap analysis
    gap_result = analyse(profile, off)
    print(f"\n[2] GAP ANALYSIS:")
    print(f"    Role Readiness Score      : {gap_result['role_readiness']:.1f}%")
    print(f"    Promotion Readiness Score : {gap_result['promotion_readiness']:.1f}%")
    if gap_result.get("next_roles"):
        print(f"    Next Role Ladder Target   : {gap_result['next_roles'][0]['name']}")

    print("\n    Top Skill Gaps Costing Most Readiness:")
    for g in gap_result.get("top_gaps", [])[:5]:
        print(f"    * {g['competency']:<40} Current: {g['current_level']:.1f} -> Target: {g['target_level']} [{g['severity'].upper()}]")

    # 3. Learning Path Recommendation
    scored = score_courses(gap_result, profile, off)
    path = build_learning_path(gap_result, profile, scored)

    print(f"\n[3] SEQUENCED LEARNING PATHWAY ({path['course_count']} courses, {path['total_hours']:.1f} hours):")
    print(f"    Projected Readiness Boost: {gap_result['role_readiness']:.1f}% -> {path['projected_readiness']:.1f}%\n")
    for stage in path.get("stages", []):
        items = stage.get("items", [])
        hours = sum(it["course"]["duration_hours"] for it in items)
        print(f"    === Stage: {stage.get('stage')} ({hours:.1f}h) ===")
        for item in items:
            c = item.get("course", {})
            print(f"      - [{c.get('source_label', 'iGOT')}] {c.get('title', item.get('course_id'))} ({c.get('duration_hours', 0)}h)")
            print(f"        Reason: {item.get('reason')}")
    print(f"\n{'='*75}\n")


def main():
    parser = argparse.ArgumentParser(description="Nirvans Competency & Path Analytics Debugger")
    parser.add_argument("--official", "-o", type=int, default=1, help="Official ID (default: 1)")
    parser.add_argument("--roles", action="store_true", help="List all 12 MoSPI roles")
    args = parser.parse_args()

    if args.roles:
        print("\n--- MoSPI Official Statistical System Roles ---")
        for r in ROLES:
            print(f"  [{r['id']}] {r['name']:<42} Level: {r['level']}")
        print()
        return

    try:
        db.init_db()
        off = db.official_by_id(args.official)
        if not off:
            print(f"Error: Official with ID {args.official} not found.")
            sys.exit(1)
        inspect_official(off)
    except Exception as e:
        print(f"Error loading database or official: {e}")
        print("Tip: Run `python run.py --seed-only` if database is not yet initialized.")


if __name__ == "__main__":
    main()
