"""
Main Blueprint.

This blueprint handles core application routes such as the home page and
error pages. It is the main entry point for users visiting the application.
"""

from flask import Blueprint

main_bp = Blueprint(
    "main",
    __name__,
    template_folder="templates",
    static_folder="static",
)

# Import routes to register them with the blueprint
from app.main import routes  # noqa: F401