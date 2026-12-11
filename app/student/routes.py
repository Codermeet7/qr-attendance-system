"""
Student routes.

Handles student dashboard and other student-related pages.
"""

from flask import Blueprint, render_template
from flask_login import login_required
from app.student import student_bp


@student_bp.route("/")
def student_placeholder():
    """Placeholder route for the student blueprint."""
    return "Student Blueprint - Routes coming in future steps."


@student_bp.route("/dashboard")
@login_required
def dashboard():
    """Student dashboard route.

    Displays a welcome message for logged-in students.
    Protected by @login_required - unauthenticated users are redirected to login.
    """
    return render_template("student/dashboard.html")