import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Base configuration class for the Flask application."""

    # Secret key used for session management and CSRF protection
    SECRET_KEY = os.environ.get("SECRET_KEY") or "dev-secret-key-change-me"

    # Database configuration read from .env file
    DB_HOST = os.environ.get("DB_HOST") or "localhost"
    DB_PORT = os.environ.get("DB_PORT") or "3306"
    DB_NAME = os.environ.get("DB_NAME") or "attendance_db"
    DB_USER = os.environ.get("DB_USER") or "root"
    DB_PASSWORD = os.environ.get("DB_PASSWORD") or ""

    # Database URI (MySQL) built from .env variables
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or \
        f"mysql+mysqldb://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

    # Disable Flask-SQLAlchemy modification tracker to save memory
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Folder where uploaded files (e.g., QR code images) will be stored
    UPLOAD_FOLDER = os.environ.get("UPLOAD_FOLDER") or "app/static/images"

    # Maximum file upload size (16 MB)
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

    # Session configuration
    SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
    SESSION_COOKIE_HTTPONLY = True  # Prevent JavaScript access to session cookie
    SESSION_COOKIE_SAMESITE = "Lax"  # Protect against CSRF via cookie
    PERMANENT_SESSION_LIFETIME = 1800  # Session expires after 30 minutes (seconds)