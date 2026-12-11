"""
Attendance model.

Represents a single attendance record for a student in a session.
"""


from app.models import db
from datetime import datetime


class Attendance(db.Model):
    """Attendance record linking a student to an attendance session."""

    __tablename__ = "attendance"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(
        db.Integer, db.ForeignKey("students.id"), nullable=False
    )
    session_id = db.Column(
        db.Integer, db.ForeignKey("attendance_sessions.id"), nullable=False
    )
    marked_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship: Many attendance records belong to one student
    student = db.relationship("Student", back_populates="attendance_records")

    # Relationship: Many attendance records belong to one session
    session = db.relationship(
        "AttendanceSession", back_populates="attendance_records"
    )

    def __repr__(self):
        return f"<Attendance student={self.student_id} session={self.session_id}>"