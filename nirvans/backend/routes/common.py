"""
Common utilities, authentication helpers, and analysis caching shared across route blueprints.
"""

from __future__ import annotations

import functools
import json
import os
import time

from flask import g, jsonify, request

from .. import db
from ..ai.gap import analyse
from ..ai.profiler import CompetencyProfiler, domain_summary, overall_score
from ..ai.recommender import build_learning_path, score_courses

FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                            "frontend")
MAX_UPLOAD = 8 * 1024 * 1024
ALLOWED_EXT = {".txt", ".md", ".markdown", ".docx", ".pptx", ".pdf", ".html", ".htm",
               ".csv", ".tsv", ".json"}
SESSION_HOURS = 12

_profiler = None
_cache = {}          # official_id -> (stamp, payload)


def profiler():
    global _profiler
    if _profiler is None:
        _profiler = CompetencyProfiler()
    return _profiler


def _token_from_request():
    auth = request.headers.get("Authorization", "")
    if auth.lower().startswith("bearer "):
        return auth[7:].strip()
    return request.args.get("token")


def current_official():
    if hasattr(g, "official"):
        return g.official
    token = _token_from_request()
    if not token:
        g.official = None
        return None
    row = db.query(
        "SELECT o.* FROM sessions s JOIN officials o ON o.id = s.official_id "
        "WHERE s.token = ? AND s.expires_at > ?",
        (token, db.now_iso()), one=True)
    g.official = row
    return row


def login_required(fn):
    @functools.wraps(fn)
    def wrapper(*a, **kw):
        if current_official() is None:
            return jsonify({"error": "authentication required"}), 401
        return fn(*a, **kw)
    return wrapper


def admin_required(fn):
    @functools.wraps(fn)
    def wrapper(*a, **kw):
        o = current_official()
        if o is None:
            return jsonify({"error": "authentication required"}), 401
        if not o["is_admin"]:
            db.log(o["id"], "rbac.denied", request.path)
            return jsonify({"error": "administrator role required"}), 403
        return fn(*a, **kw)
    return wrapper


def _stamp(official_id):
    row = db.query(
        "SELECT (SELECT updated_at FROM officials WHERE id = ?) AS u,"
        " (SELECT COUNT(*) FROM trainings WHERE official_id = ?) AS t,"
        " (SELECT COUNT(*) FROM enrolments WHERE official_id = ?) AS e,"
        " (SELECT IFNULL(MAX(updated_at),'') FROM competency_scores WHERE official_id = ?) AS c,"
        " (SELECT IFNULL(MAX(updated_at),'') FROM self_assessment WHERE official_id = ?) AS s",
        (official_id,) * 5, one=True)
    return json.dumps(row, sort_keys=True)


def analysis_for(official_id, force=False):
    """Profile + gap analysis + recommendations + path, cached until the data changes."""
    stamp = _stamp(official_id)
    cached = _cache.get(official_id)
    if cached and cached[0] == stamp and not force:
        return cached[1]

    row = db.official_by_id(official_id)
    payload = db.official_payload(row)
    enrols = db.enrolments_for(official_id)
    completed = [e["course_id"] for e in enrols if e["status"] == "completed"]
    in_progress = [e["course_id"] for e in enrols if e["status"] == "in_progress"]

    peers = db.query(
        "SELECT e.course_id, COUNT(*) n FROM enrolments e JOIN officials o "
        "ON o.id = e.official_id WHERE e.status='completed' AND o.role_id = ? "
        "AND o.id <> ? GROUP BY e.course_id",
        (row["role_id"], official_id))
    peer_completions = {p["course_id"]: p["n"] for p in peers}

    t0 = time.time()
    profile = profiler().build(payload)
    gaps = analyse(profile, payload)
    scored = score_courses(gaps, profile, payload, completed_ids=completed,
                           in_progress_ids=in_progress, peer_completions=peer_completions)
    path = build_learning_path(gaps, profile, scored)

    result = {
        "official": payload,
        "profile": profile,
        "domain_summary": domain_summary(profile),
        "overall_score": overall_score(profile),
        "analysis": gaps,
        "recommendations": scored,
        "path": path,
        "enrolments": enrols,
        "completed": len(completed),
        "hours": sum(e["hours"] or 0 for e in enrols if e["status"] == "completed"),
        "compute_ms": int((time.time() - t0) * 1000),
    }
    _cache[official_id] = (stamp, result)
    return result


def _slim_course(c):
    return {k: c[k] for k in ("id", "title", "provider", "source", "source_label", "level",
                              "duration_hours", "description", "languages", "modality",
                              "rating", "url", "competencies") if k in c}


def _slim_reco(r):
    return {
        "course_id": r["course_id"],
        "course": _slim_course(r["course"]),
        "match_percent": r["match_percent"],
        "score": r["score"],
        "covers": r["covers"],
        "components": r["components"],
        "reason": r["reason"],
        "in_progress": r["in_progress"],
        "sequence": r.get("sequence"),
        "expected_uplift": r.get("expected_uplift"),
    }


def _user_dto(row):
    from ..data.roles import ROLE_BY_ID
    if not row:
        return None
    return {
        "id": row["id"], "name": row["name"], "emp_code": row["emp_code"],
        "email": row["email"], "role_id": row["role_id"],
        "role_name": ROLE_BY_ID.get(row["role_id"], {}).get("name", row["role_id"]),
        "designation": row["designation"], "department": row["department"],
        "location": row["location"], "is_admin": bool(row["is_admin"]),
        "years_experience": row["years_experience"], "years_in_role": row["years_in_role"],
        "qualification": row["qualification"], "specialisation": row["specialisation"],
        "current_assignment": row["current_assignment"],
        "preferred_language": row["preferred_language"],
    }
