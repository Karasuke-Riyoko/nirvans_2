"""
Course catalogue endpoints (iGOT Karmayogi & NSSTA TPAC).
"""

from __future__ import annotations

from flask import Blueprint, jsonify, request

from .. import igot
from ..ai.recommender import search
from ..data.competencies import COMPETENCY_BY_ID
from .common import _slim_course

catalogue_bp = Blueprint("catalogue", __name__)


@catalogue_bp.get("/api/catalogue")
def catalogue():
    q = (request.args.get("q") or "").strip()
    source = request.args.get("source")
    level = request.args.get("level")
    items = igot.catalogue()
    if q:
        ranked = {c["course"]["id"]: c["similarity"] for c in search(q, top_k=40)}
        ql = q.lower()
        items = [c for c in items
                 if c["id"] in ranked or ql in c["title"].lower()
                 or ql in c["description"].lower()]
        items.sort(key=lambda c: -ranked.get(c["id"], 0.0))
    if source:
        items = [c for c in items if c["source"] == source]
    if level:
        items = [c for c in items if c["level"] == level]
    return jsonify({"count": len(items),
                    "courses": [_slim_course(c) for c in items[:80]],
                    "igot_status": igot.status()})


@catalogue_bp.get("/api/catalogue/<course_id>")
def course_detail(course_id):
    c = igot.get_course(course_id)
    if not c:
        return jsonify({"error": "not found"}), 404
    return jsonify({
        "course": _slim_course(c),
        "competencies": [
            {"competency_id": cid, "level": lvl,
             "competency": COMPETENCY_BY_ID[cid]["name"] if cid in COMPETENCY_BY_ID else cid,
             "domain": COMPETENCY_BY_ID[cid]["domain"] if cid in COMPETENCY_BY_ID else None}
            for cid, lvl in c["competencies"].items()
        ],
    })
