"""
Database models package for the attendance system.

This package registers all database models with SQLAlchemy.
The db and migrate instances are imported from app.extensions to ensure
a single shared instance across the entire application.
"""

# Import shared database and migrate instances from extensions
from app.extensions import db, migrate  # noqa: F401

# Import all models to register them with SQLAlchemy
from app.models.faculty import Faculty  # noqa: F401
from app.models.student import Student  # noqa: F401
from app.models.course import Course  # noqa: F401
from app.models.class_model import Class  # noqa: F401
from app.models.subject import Subject  # noqa: F401
from app.models.attendance_session import AttendanceSession  # noqa: F401
from app.models.attendance import Attendance  # noqa: F401