"""
System metadata, health checks, and competency framework definition endpoints.
"""

from __future__ import annotations

from flask import Blueprint, jsonify

from .. import db, igot
from ..ai import llm
from ..ai.embeddings import get_index
from ..data.competencies import COMPETENCIES, DOMAINS, PROFICIENCY_LEVELS
from ..data.roles import DEPARTMENTS, ROLES

system_bp = Blueprint("system", __name__)


@system_bp.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "time": db.now_iso(),
        "semantic_backend": get_index().backend,
        "llm": llm.status(),
        "igot": igot.status(),
        "officials": db.query("SELECT COUNT(*) n FROM officials", one=True)["n"],
    })


@system_bp.get("/api/framework")
def framework():
    return jsonify({
        "domains": DOMAINS,
        "proficiency_levels": PROFICIENCY_LEVELS,
        "competencies": COMPETENCIES,
        "roles": [{k: r[k] for k in ("id", "name", "level", "group", "description",
                                     "critical", "next_roles")} for r in ROLES],
        "departments": DEPARTMENTS,
    })


@system_bp.get("/api/system/network")
def network_info():
    import os
    import socket
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(0.3)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
    except Exception:
        ip = "127.0.0.1"
    port = int(os.environ.get("PORT", 5000))
    return jsonify({
        "ip": ip,
        "port": port,
        "url": f"http://{ip}:{port}",
        "is_lan": ip != "127.0.0.1",
        "qr_image": "/wifi_qr.png"
    })

