"""
AttendanceSession model.

Represents a single class session for which attendance is taken.
A faculty member generates a session token (QR code) for students to scan.
"""


from app.models import db
from datetime import datetime


class AttendanceSession(db.Model):
    """Attendance session created by a faculty for a specific class and subject."""

    __tablename__ = "attendance_sessions"

    id = db.Column(db.Integer, primary_key=True)
    session_token = db.Column(db.String(100), unique=True, nullable=False)
    faculty_id = db.Column(
        db.Integer, db.ForeignKey("faculty.id"), nullable=False
    )
    class_id = db.Column(
        db.Integer, db.ForeignKey("classes.id"), nullable=False
    )
    subject_id = db.Column(
        db.Integer, db.ForeignKey("subjects.id"), nullable=False
    )
    start_time = db.Column(db.DateTime, default=datetime.utcnow)
    end_time = db.Column(db.DateTime, nullable=True)
    is_active = db.Column(db.Boolean, default=True)

    # Relationship: Many sessions are created by one faculty
    faculty = db.relationship("Faculty", back_populates="attendance_sessions")

    # Relationship: Many sessions belong to one class
    class_ref = db.relationship("Class", back_populates="attendance_sessions")

    # Relationship: Many sessions are for one subject
    subject = db.relationship("Subject")

    # Relationship: One session has many attendance records
    attendance_records = db.relationship(
        "Attendance",
        back_populates="session",
        cascade="all, delete-orphan",
    )

    def __repr__(self):
        return f"<AttendanceSession {self.session_token}>"