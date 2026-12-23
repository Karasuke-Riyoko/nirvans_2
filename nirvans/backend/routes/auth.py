"""
Authentication and current user session endpoints.
"""

from __future__ import annotations

import secrets
from datetime import datetime, timedelta, timezone

from flask import Blueprint, jsonify, request

from .. import db
from .common import SESSION_HOURS, _token_from_request, _user_dto, current_official, login_required

auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/api/auth/login")
def login():
    data = request.get_json(silent=True) or {}
    ident = (data.get("identifier") or "").strip()
    pwd = data.get("password") or ""
    row = db.official_by_login(ident) if ident else None
    if not row or not db.verify_password(pwd, row["password_hash"]):
        db.log(row["id"] if row else None, "auth.failed", ident)
        return jsonify({"error": "Invalid credentials"}), 401

    token = secrets.token_urlsafe(32)
    expires = (datetime.now(timezone.utc)
               + timedelta(hours=SESSION_HOURS)).isoformat(timespec="seconds")
    db.execute("INSERT INTO sessions (token, official_id, created_at, expires_at) "
               "VALUES (?,?,?,?)", (token, row["id"], db.now_iso(), expires))
    db.log(row["id"], "auth.login")
    return jsonify({"token": token, "expires_at": expires, "user": _user_dto(row)})


@auth_bp.post("/api/auth/logout")
@login_required
def logout():
    db.execute("DELETE FROM sessions WHERE token = ?", (_token_from_request(),))
    return jsonify({"ok": True})


@auth_bp.get("/api/me")
@login_required
def me():
    return jsonify(_user_dto(current_official()))
