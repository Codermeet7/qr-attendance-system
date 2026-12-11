"""
Attendance Blueprint.

This blueprint will handle attendance-related routes (marking attendance, viewing reports, etc.)
in future steps. Currently it is a placeholder with no routes implemented.
"""

from flask import Blueprint

attendance_bp = Blueprint(
    "attendance",
    __name__,
    url_prefix="/attendance",
    template_folder="templates",
    static_folder="static",
)

# Import routes to register them with the blueprint
from app.attendance import routes  # noqa: F401