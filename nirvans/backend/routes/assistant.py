"""
Learning Assistant endpoints (grounded conversational AI tutor).
"""

from __future__ import annotations

from flask import Blueprint, jsonify, request

from .. import db
from ..ai import assistant as assistant_mod
from .common import analysis_for, current_official, login_required

assistant_bp = Blueprint("assistant", __name__)


@assistant_bp.post("/api/assistant")
@login_required
def assistant():
    o = current_official()
    data = request.get_json(silent=True) or {}
    message = str(data.get("message") or "").strip()[:4000]
    history = data.get("history") if isinstance(data.get("history"), list) else []
    if not message:
        return jsonify({"error": "empty message"}), 400
    res = analysis_for(o["id"])
    context = {
        "name": o["name"],
        "role_name": res["analysis"]["role_name"],
        "department": o["department"],
        "role_readiness": res["analysis"]["role_readiness"],
        "promotion_readiness": res["analysis"]["promotion_readiness"],
        "next_roles": res["analysis"]["next_roles"],
        "top_gaps": res["analysis"]["top_gaps"],
        "path_courses": [{"course_id": i["course_id"], "reason": i["reason"]}
                         for s in res["path"]["stages"] for i in s["items"]],
        "completed_count": res["completed"],
        "learning_hours": round(res["hours"], 1),
    }
    print(f"\n>> [AI ASSISTANT] Query from {o['name']} ({context['role_name']}): \"{message}\"")
    out = assistant_mod.Assistant().answer(message, context, history=history)
    engine_str = out.get('engine', 'unknown')
    sources_cnt = len(out.get('sources', []))
    print(f">> [AI ASSISTANT] Engine: [{engine_str}] | Retrieved {sources_cnt} sources | Intent: {out.get('intent')}")
    print(">> [AI ASSISTANT] Generation complete. Status: 200 OK\n")
    db.log(o["id"], "assistant.query", out["intent"])
    return jsonify(out)


@assistant_bp.get("/api/assistant/prompts")
@login_required
def assistant_prompts():
    return jsonify({"prompts": assistant_mod.SUGGESTED_PROMPTS})
