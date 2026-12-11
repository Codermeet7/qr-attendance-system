"""
Student model.

Represents a student enrolled in a class.
"""


from app.models import db
from app.extensions import bcrypt
from flask_login import UserMixin
from datetime import datetime


class Student(db.Model, UserMixin):
    """Student who can mark attendance for classes."""

    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(20), unique=True, nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    class_id = db.Column(db.Integer, db.ForeignKey("classes.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship: Many students belong to one class
    class_ref = db.relationship("Class", back_populates="students")

    # Relationship: One student can have many attendance records
    attendance_records = db.relationship(
        "Attendance",
        back_populates="student",
        cascade="all, delete-orphan",
    )

    def get_id(self):
        """Return a unique identifier for Flask-Login.

        Uses a composite string "student:<id>" to avoid ID collisions
        between Faculty and Student models.
        """
        return f"student:{self.id}"

    def check_password(self, password):
        """Check if the provided password matches the stored hash."""
        return bcrypt.check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<Student {self.student_id}: {self.full_name}>"