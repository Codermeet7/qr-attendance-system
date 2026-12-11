"""
Class model.

Represents a class (e.g., "Section A") within a course.
Note: The Python class is named `Class` but the database table is `classes`.
"""


from app.models import db


class Class(db.Model):
    """Class (section) that students enroll in and attendance sessions belong to."""

    __tablename__ = "classes"

    id = db.Column(db.Integer, primary_key=True)
    class_name = db.Column(db.String(50), nullable=False)
    semester = db.Column(db.String(20), nullable=False)
    course_id = db.Column(
        db.Integer, db.ForeignKey("courses.id"), nullable=False
    )

    # Relationship: Many classes belong to one course
    course = db.relationship("Course", back_populates="classes")

    # Relationship: One class has many students
    students = db.relationship(
        "Student", back_populates="class_ref", cascade="all, delete-orphan"
    )

    # Relationship: One class can have many attendance sessions
    attendance_sessions = db.relationship(
        "AttendanceSession",
        back_populates="class_ref",
        cascade="all, delete-orphan",
    )

    def __repr__(self):
        return f"<Class {self.class_name}: {self.semester}>"