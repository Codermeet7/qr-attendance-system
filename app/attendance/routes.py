"""
Attendance routes.

Attendance routes (marking attendance, QR scanning, reports, etc.) will be
implemented in future steps. This file is a placeholder to preserve the
blueprint structure.
"""

from flask import Blueprint
from app.attendance import attendance_bp


@attendance_bp.route("/")
def attendance_placeholder():
    """Placeholder route for the attendance blueprint."""
    return "Attendance Blueprint - Routes coming in future steps."