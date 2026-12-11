"""
Authentication Blueprint.

This blueprint will handle authentication-related routes (login, logout, etc.)
in future steps. Currently it is a placeholder with no routes implemented.
"""

from flask import Blueprint

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth",
    template_folder="templates",
    static_folder="static",
)

# Import routes to register them with the blueprint
from app.auth import routes  # noqa: F401