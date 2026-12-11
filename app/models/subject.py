"""
Subject model.

Represents a subject (e.g., "Database Systems") within a course.
"""


from app.models import db


class Subject(db.Model):
    """Subject that belongs to a course and is taught in attendance sessions."""

    __tablename__ = "subjects"

    id = db.Column(db.Integer, primary_key=True)
    subject_name = db.Column(db.String(100), nullable=False)
    subject_code = db.Column(db.String(20), nullable=False)
    course_id = db.Column(
        db.Integer, db.ForeignKey("courses.id"), nullable=False
    )

    # Relationship: Many subjects belong to one course
    course = db.relationship("Course", back_populates="subjects")

    def __repr__(self):
        return f"<Subject {self.subject_code}: {self.subject_name}>"