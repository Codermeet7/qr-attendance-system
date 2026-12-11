"""
Student Blueprint.

This blueprint will handle student-related routes (student dashboard, etc.)
in future steps. Currently it is a placeholder with no routes implemented.
"""

from flask import Blueprint

student_bp = Blueprint(
    "student",
    __name__,
    url_prefix="/student",
    template_folder="templates",
    static_folder="static",
)

# Import routes to register them with the blueprint
from app.student import routes  # noqa: F401