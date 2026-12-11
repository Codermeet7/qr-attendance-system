"""
Main routes.

Defines the home page route and other core application routes.
"""

from flask import render_template
from app.main import main_bp


@main_bp.route("/")
def home():
    """Home page route.

    Displays a welcome message confirming the project setup is complete.
    """
    return render_template("home.html")