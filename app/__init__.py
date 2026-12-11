from flask import Flask, render_template
from config import Config
from app.extensions import db, migrate, bcrypt, login_manager, csrf


def create_app(config_class=Config):
    """Application factory: creates and configures the Flask app."""

    app = Flask(__name__)
    app.config.from_object(config_class)

    # ------------------------------------------------------------------
    # Initialize Flask extensions
    # ------------------------------------------------------------------
    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    # ------------------------------------------------------------------
    # Configure Flask-Login
    # ------------------------------------------------------------------
    login_manager.login_view = "auth.faculty_login"
    login_manager.login_message = "Please log in to access this page."
    login_manager.login_message_category = "info"

    # Placeholder user_loader (no authentication implemented yet)
    # Returns None so Flask-Login does not crash when accessing current_user
    @login_manager.user_loader
    def load_user(user_id):
        """Flask-Login user loader callback.

        Receives a composite user_id string like "faculty:1" or "student:1",
        parses the type and ID, and queries the appropriate model.
        """
        try:
            user_type, user_id = user_id.split(":")
            user_id = int(user_id)
        except (ValueError, AttributeError):
            return None

        if user_type == "faculty":
            return Faculty.query.get(user_id)
        elif user_type == "student":
            return Student.query.get(user_id)
        return None

    # ------------------------------------------------------------------
    # Import all models so they are registered with SQLAlchemy
    # ------------------------------------------------------------------
    from app.models import (  # noqa: F401
        Faculty,
        Student,
        Course,
        Class,
        Subject,
        AttendanceSession,
        Attendance,
    )

    # ------------------------------------------------------------------
    # Register Blueprints
    # ------------------------------------------------------------------
    from app.main import main_bp
    from app.auth import auth_bp
    from app.faculty import faculty_bp
    from app.student import student_bp
    from app.attendance import attendance_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(faculty_bp)
    app.register_blueprint(student_bp)
    app.register_blueprint(attendance_bp)

    # ------------------------------------------------------------------
    # Custom error pages
    # ------------------------------------------------------------------
    @app.errorhandler(404)
    def page_not_found(e):
        """Renders a custom 404 page when a route is not found."""
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def internal_server_error(e):
        """Renders a custom 500 page when a server error occurs."""
        return render_template("500.html"), 500

    @app.errorhandler(403)
    def forbidden(e):
        """Renders a custom 403 page when access is denied."""
        return render_template("403.html"), 403

    # ------------------------------------------------------------------
    # Database connection error handling
    # ------------------------------------------------------------------
    with app.app_context():
        try:
            db.engine.connect()
        except Exception as e:
            print("\n" + "=" * 60)
            print("DATABASE CONNECTION ERROR")
            print("=" * 60)
            print("Could not connect to the MySQL database.")
            print("")
            print("Please check the following:")
            print("1. MySQL server is running.")
            print("2. Database credentials in your .env file are correct.")
            print("3. The database specified in DB_NAME exists.")
            print("")
            print("Current settings:")
            print(f"   Host: {Config.DB_HOST}")
            print(f"   Port: {Config.DB_PORT}")
            print(f"   Database: {Config.DB_NAME}")
            print(f"   User: {Config.DB_USER}")
            print("=" * 60 + "\n")

    return app