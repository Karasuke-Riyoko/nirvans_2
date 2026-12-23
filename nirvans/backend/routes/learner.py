"""
Learner endpoints: profile, gaps analysis, recommendations, path, and enrolments.
"""

from __future__ import annotations

from datetime import datetime, timezone

from flask import Blueprint, jsonify, request

from .. import db, igot
from ..data.competencies import COMPETENCIES, COMPETENCY_BY_ID, DOMAINS
from ..data.courses import COURSE_BY_ID
from ..data.roles import ROLE_BY_ID
from .common import (_cache, _slim_course, _slim_reco, analysis_for,
                     current_official, login_required)

learner_bp = Blueprint("learner", __name__)


@learner_bp.get("/api/me/profile")
@login_required
def my_profile():
    res = analysis_for(current_official()["id"])
    return jsonify({
        "official": res["official"],
        "profile": [
            {"competency_id": c["id"], "competency": c["name"], "domain": c["domain"],
             "domain_name": DOMAINS[c["domain"]]["name"],
             "colour": DOMAINS[c["domain"]]["colour"],
             "description": c["description"],
             **res["profile"][c["id"]]}
            for c in COMPETENCIES
        ],
        "domain_summary": res["domain_summary"],
        "overall_score": res["overall_score"],
        "compute_ms": res["compute_ms"],
    })


@learner_bp.put("/api/me/profile")
@login_required
def update_profile():
    o = current_official()
    data = request.get_json(silent=True) or {}
    fields = ["designation", "department", "location", "qualification",
              "specialisation", "current_assignment", "preferred_language"]
    sets, args = [], []
    for f in fields:
        if f in data:
            sets.append(f"{f} = ?")
            args.append(str(data[f])[:600])
    for f in ["years_experience", "years_in_role"]:
        if f in data:
            try:
                val = float(data[f])
            except (TypeError, ValueError):
                continue
            if val != val:          # NaN
                continue
            sets.append(f"{f} = ?")
            args.append(max(0.0, min(45.0, val)))
    if data.get("role_id") in ROLE_BY_ID:
        sets.append("role_id = ?")
        args.append(data["role_id"])
    if sets:
        sets.append("updated_at = ?")
        args.append(db.now_iso())
        args.append(o["id"])
        db.execute(f"UPDATE officials SET {', '.join(sets)} WHERE id = ?", args)

    if isinstance(data.get("trainings"), list):
        db.execute("DELETE FROM trainings WHERE official_id = ?", (o["id"],))
        for t in data["trainings"][:60]:
            db.execute("INSERT INTO trainings (official_id, course_id, title, year, notes) "
                       "VALUES (?,?,?,?,?)",
                       (o["id"], (t.get("course_id") or None),
                        str(t.get("title") or "")[:250],
                        int(t["year"]) if str(t.get("year", "")).isdigit() else None,
                        str(t.get("notes") or "")[:500]))

    if isinstance(data.get("self_assessment"), dict):
        for cid, lvl in list(data["self_assessment"].items())[:80]:
            if cid not in COMPETENCY_BY_ID:
                continue
            try:
                lvl = max(0.0, min(5.0, float(lvl)))
            except (TypeError, ValueError):
                continue
            db.execute(
                "INSERT INTO self_assessment (official_id, competency_id, level, updated_at) "
                "VALUES (?,?,?,?) ON CONFLICT(official_id, competency_id) "
                "DO UPDATE SET level = excluded.level, updated_at = excluded.updated_at",
                (o["id"], cid, lvl, db.now_iso()))

    db.log(o["id"], "profile.update", sorted(data.keys()))
    _cache.pop(o["id"], None)
    return jsonify({"ok": True, "profile": analysis_for(o["id"], force=True)["domain_summary"]})


@learner_bp.get("/api/me/gaps")
@login_required
def my_gaps():
    res = analysis_for(current_official()["id"])
    return jsonify(res["analysis"])


@learner_bp.get("/api/me/recommendations")
@login_required
def my_recommendations():
    res = analysis_for(current_official()["id"])
    try:
        limit = max(1, min(int(request.args.get("limit", 12)), 40))
    except (TypeError, ValueError):
        limit = 12
    return jsonify({
        "recommendations": [_slim_reco(r) for r in res["recommendations"][:limit]],
        "weights": {"note": "hybrid score components are returned per item"},
    })


@learner_bp.get("/api/me/path")
@login_required
def my_path():
    res = analysis_for(current_official()["id"])
    p = res["path"]
    return jsonify({
        **{k: p[k] for k in ("total_hours", "course_count", "igot_count", "tpac_count",
                             "current_readiness", "projected_readiness",
                             "readiness_uplift", "estimated_weeks")},
        "stages": [{"stage": s["stage"], "items": [_slim_reco(i) for i in s["items"]]}
                   for s in p["stages"]],
    })


@learner_bp.get("/api/me/enrolments")
@login_required
def my_enrolments():
    rows = db.enrolments_for(current_official()["id"])
    out = []
    for r in rows:
        c = COURSE_BY_ID.get(r["course_id"])
        out.append({**r, "course": _slim_course(c) if c else None})
    return jsonify({"enrolments": out})


@learner_bp.post("/api/me/enrol")
@login_required
def enrol():
    o = current_official()
    data = request.get_json(silent=True) or {}
    cid = data.get("course_id")
    course = igot.get_course(cid) if cid else None
    if not course:
        return jsonify({"error": "unknown course"}), 400
    existing = db.query("SELECT id FROM enrolments WHERE official_id=? AND course_id=?",
                        (o["id"], cid), one=True)
    if existing:
        return jsonify({"ok": True, "message": "Already enrolled."})
    remote = igot.enrol(o["igot_user_id"] or o["emp_code"], cid)
    db.execute("INSERT INTO enrolments (official_id, course_id, status, enrolled_on, source)"
               " VALUES (?,?,?,?,?)",
               (o["id"], cid, "in_progress", db.now_iso(),
                "igot" if remote.get("remote") else "platform"))
    db.log(o["id"], "enrol", cid)
    _cache.pop(o["id"], None)
    return jsonify({"ok": True, "message": remote["message"]})


@learner_bp.post("/api/me/enrolments/<int:enrol_id>/progress")
@login_required
def update_progress(enrol_id):
    o = current_official()
    data = request.get_json(silent=True) or {}
    row = db.query("SELECT * FROM enrolments WHERE id=? AND official_id=?",
                   (enrol_id, o["id"]), one=True)
    if not row:
        return jsonify({"error": "not found"}), 404
    try:
        progress = max(0.0, min(100.0, float(data.get("progress", row["progress"]))))
    except (TypeError, ValueError):
        progress = row["progress"]
    course = COURSE_BY_ID.get(row["course_id"])
    hours = round((course["duration_hours"] if course else 0) * progress / 100.0, 1)
    status = "completed" if progress >= 100 else "in_progress"
    db.execute("UPDATE enrolments SET progress=?, hours=?, status=?, completed_on=? "
               "WHERE id=?",
               (progress, hours, status,
                db.now_iso() if status == "completed" else None, enrol_id))

    if status == "completed" and course:
        db.execute("INSERT INTO trainings (official_id, course_id, title, year) "
                   "VALUES (?,?,?,?)",
                   (o["id"], row["course_id"], course["title"],
                    datetime.now(timezone.utc).year))
        db.log(o["id"], "course.completed", row["course_id"])
    _cache.pop(o["id"], None)
    return jsonify({"ok": True, "status": status, "progress": progress})
