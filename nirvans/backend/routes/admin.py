"""
Administrator analytics, workforce forecasting, capacity planning, and audit log endpoints.
"""

from __future__ import annotations

from flask import Blueprint, jsonify

from .. import db
from ..ai import analytics
from .common import admin_required, analysis_for

admin_bp = Blueprint("admin", __name__)


def _all_records():
    records = []
    for row in db.all_officials():
        res = analysis_for(row["id"])
        records.append({"official": res["official"], "profile": res["profile"],
                        "analysis": res["analysis"], "completed": res["completed"],
                        "hours": res["hours"]})
    return records


@admin_bp.get("/api/admin/overview")
@admin_required
def admin_overview():
    records = _all_records()
    enrols = db.all_enrolments()
    return jsonify({
        "workforce": analytics.workforce_summary(records),
        "effectiveness": analytics.training_effectiveness(records, enrols),
        "heatmap": analytics.domain_heatmap(records),
        "top_gaps": analytics.competency_distribution(records)[:12],
    })


@admin_bp.get("/api/admin/competencies")
@admin_required
def admin_competencies():
    return jsonify({"competencies": analytics.competency_distribution(_all_records())})


@admin_bp.get("/api/admin/forecast")
@admin_required
def admin_forecast():
    return jsonify(analytics.predict_skill_demand(_all_records(), db.all_enrolments()))


@admin_bp.get("/api/admin/capacity-plan")
@admin_required
def admin_capacity():
    return jsonify(analytics.capacity_plan(_all_records(), db.all_enrolments()))


@admin_bp.get("/api/admin/officials")
@admin_required
def admin_officials():
    rows = []
    for r in _all_records():
        o, a = r["official"], r["analysis"]
        rows.append({
            "id": o["id"], "name": o["name"], "emp_code": o["emp_code"],
            "role": a["role_name"], "role_id": o["role_id"],
            "department": o["department"],
            "readiness": a["role_readiness"],
            "promotion_readiness": a["promotion_readiness"],
            "critical_gaps": a["severity_counts"].get("critical", 0),
            "high_gaps": a["severity_counts"].get("high", 0),
            "completed": r["completed"], "hours": round(r["hours"], 1),
            "top_gap": a["top_gaps"][0]["competency"] if a["top_gaps"] else None,
        })
    rows.sort(key=lambda r: r["readiness"])
    return jsonify({"officials": rows})


@admin_bp.get("/api/admin/audit")
@admin_required
def admin_audit():
    return jsonify({"events": db.query(
        "SELECT a.*, o.name FROM audit_log a LEFT JOIN officials o ON o.id=a.official_id "
        "ORDER BY a.id DESC LIMIT 100")})
