"""
Modular Route Blueprints for Nirvans.
"""

from .admin import admin_bp
from .assessments import assessments_bp
from .assistant import assistant_bp
from .auth import auth_bp
from .catalogue import catalogue_bp
from .learner import learner_bp
from .system import system_bp


def register_blueprints(app):
    """Register all modular route blueprints onto the Flask application."""
    app.register_blueprint(system_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(learner_bp)
    app.register_blueprint(catalogue_bp)
    app.register_blueprint(assessments_bp)
    app.register_blueprint(assistant_bp)
    app.register_blueprint(admin_bp)
