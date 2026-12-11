"""
Authentication routes.

Handles faculty and student login, and logout functionality.
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required
from app.extensions import bcrypt
from app.auth import auth_bp
from app.auth.forms import FacultyLoginForm, StudentLoginForm
from app.models import Faculty, Student


@auth_bp.route("/faculty/login", methods=["GET", "POST"])
def faculty_login():
    """Faculty login route.

    GET: Display the faculty login form.
    POST: Validate the form, find faculty by email, verify password,
          log the user in, and redirect to the faculty dashboard.
    """
    form = FacultyLoginForm()

    if form.validate_on_submit():
        faculty = Faculty.query.filter_by(email=form.email.data).first()

        if faculty and faculty.check_password(form.password.data):
            login_user(faculty, remember=form.remember.data)
            flash("Login successful! Welcome, " + faculty.full_name + ".", "success")
            next_page = request.args.get("next")
            return redirect(next_page or url_for("faculty.dashboard"))
        else:
            flash("Invalid email or password.", "danger")

    return render_template("auth/faculty_login.html", form=form)


@auth_bp.route("/student/login", methods=["GET", "POST"])
def student_login():
    """Student login route.

    GET: Display the student login form.
    POST: Validate the form, find student by email, verify password,
          log the user in, and redirect to the student dashboard.
    """
    form = StudentLoginForm()

    if form.validate_on_submit():
        student = Student.query.filter_by(email=form.email.data).first()

        if student and student.check_password(form.password.data):
            login_user(student, remember=form.remember.data)
            flash("Login successful! Welcome, " + student.full_name + ".", "success")
            next_page = request.args.get("next")
            return redirect(next_page or url_for("student.dashboard"))
        else:
            flash("Invalid email or password.", "danger")

    return render_template("auth/student_login.html", form=form)


@auth_bp.route("/logout")
@login_required
def logout():
    """Logout route.

    Clears the user session and redirects to the home page.
    """
    logout_user()
    flash("You have been logged out successfully.", "success")
    return redirect(url_for("main.home"))