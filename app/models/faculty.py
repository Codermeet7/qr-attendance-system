"""
Faculty model.

Represents a faculty member (instructor/professor) in the system.
"""

from app.models import db
from app.extensions import bcrypt
from flask_login import UserMixin
from datetime import datetime


class Faculty(db.Model, UserMixin):
    """Faculty member who conducts classes and creates attendance sessions."""

    __tablename__ = "faculty"

    id = db.Column(db.Integer, primary_key=True)
    faculty_id = db.Column(db.String(20), unique=True, nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship: One faculty can create many attendance sessions
    attendance_sessions = db.relationship(
        "AttendanceSession",
        back_populates="faculty",
        cascade="all, delete-orphan",
    )

    def get_id(self):
        """Return a unique identifier for Flask-Login.

        Uses a composite string "faculty:<id>" to avoid ID collisions
        between Faculty and Student models.
        """
        return f"faculty:{self.id}"

    def check_password(self, password):
        """Check if the provided password matches the stored hash."""
        return bcrypt.check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<Faculty {self.faculty_id}: {self.full_name}>"