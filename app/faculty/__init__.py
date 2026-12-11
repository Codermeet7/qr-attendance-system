"""
Faculty Blueprint.

This blueprint will handle faculty-related routes (faculty dashboard, etc.)
in future steps. Currently it is a placeholder with no routes implemented.
"""

from flask import Blueprint

faculty_bp = Blueprint(
    "faculty",
    __name__,
    url_prefix="/faculty",
    template_folder="templates",
    static_folder="static",
)

# Import routes to register them with the blueprint
from app.faculty import routes  # noqa: F401