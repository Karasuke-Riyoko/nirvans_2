"""
Flask application: Modular REST API + static SPA host.

Security posture:
  * token-based sessions with server-side revocation and expiry
  * PBKDF2-SHA256 password storage, never plaintext
  * role-based access control - every /api/admin/* route is closed to learners
  * parameterised SQL throughout, no string-built queries
  * an append-only audit log of privileged and data-changing actions
  * upload size caps and an allow-list of file types for the assessment engine
"""

from __future__ import annotations

import os
from flask import Flask, jsonify, send_from_directory

from . import db
from .routes import register_blueprints
from .routes.common import (
    FRONTEND_DIR,
    MAX_UPLOAD,
    _token_from_request,
    _user_dto,
    admin_required,
    analysis_for,
    current_official,
    login_required,
    profiler,
)

# Re-export for backward compatibility with tests or scripts
__all__ = [
    "create_app",
    "current_official",
    "login_required",
    "admin_required",
    "analysis_for",
    "profiler",
    "_user_dto",
]


def create_app():
    app = Flask(__name__, static_folder=None)
    app.config["MAX_CONTENT_LENGTH"] = MAX_UPLOAD
    app.json.sort_keys = False  # preserve deliberate ordering of dashboard series
    db.init_db()

    @app.after_request
    def security_headers(resp):
        resp.headers.setdefault("X-Content-Type-Options", "nosniff")
        resp.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        resp.headers.setdefault("Referrer-Policy", "same-origin")
        resp.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; "
            "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
            "font-src 'self' data: https://fonts.gstatic.com; "
            "img-src 'self' data: blob:; "
            "object-src 'self' blob:; "
            "frame-src 'self' blob:",
        )
        return resp

    # Register decoupled route blueprints
    register_blueprints(app)

    # Start non-blocking background warmup (GPU VRAM model hot-locking & vector embeddings)
    def _warmup():
        try:
            from .ai import embeddings, llm
            embeddings.get_index()
            llm.prewarm()
        except Exception:
            pass

    import threading
    threading.Thread(target=_warmup, daemon=True).start()

    # Static file serving for SPA
    @app.get("/")
    def index():
        return send_from_directory(FRONTEND_DIR, "index.html")

    @app.get("/<path:path>")
    def static_files(path):
        full = os.path.join(FRONTEND_DIR, path)
        if os.path.isfile(full):
            return send_from_directory(FRONTEND_DIR, path)
        if "." in os.path.basename(path) or path.startswith("api/"):
            return jsonify({"error": "not found"}), 404      # missing asset / unknown API route
        return send_from_directory(FRONTEND_DIR, "index.html")

    @app.errorhandler(413)
    def too_large(_):
        return jsonify({"error": "Upload exceeds the 8 MB limit."}), 413

    return app
