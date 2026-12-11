"""
Course model.

Represents a course (e.g., "Computer Science 101") offered by the institution.
"""


from app.models import db


class Course(db.Model):
    """Course that contains classes and subjects."""

    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    course_name = db.Column(db.String(100), nullable=False)
    course_code = db.Column(db.String(20), nullable=False)
    description = db.Column(db.Text, nullable=True)

    # Relationship: One course has many classes
    classes = db.relationship(
        "Class", back_populates="course", cascade="all, delete-orphan"
    )

    # Relationship: One course has many subjects
    subjects = db.relationship(
        "Subject", back_populates="course", cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Course {self.course_code}: {self.course_name}>"