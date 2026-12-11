"""
Faculty Management Forms.

Defines Flask-WTF forms for Course, Class, Subject, and Student CRUD operations.
"""

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length, ValidationError
from app.models import Course, Class, Subject, Student


class CourseForm(FlaskForm):
    """Form for adding and editing courses."""

    course_name = StringField(
        "Course Name",
        validators=[DataRequired(message="Course name is required.")],
        render_kw={"placeholder": "e.g. Computer Science"},
    )
    course_code = StringField(
        "Course Code",
        validators=[DataRequired(message="Course code is required.")],
        render_kw={"placeholder": "e.g. CS101"},
    )
    description = TextAreaField(
        "Description",
        validators=[],
        render_kw={"placeholder": "Optional description", "rows": 3},
    )
    submit = SubmitField("Save Course")

    def validate_course_code(self, field):
        """Ensure course code is unique (except for the current course being edited)."""
        course_id = getattr(self, "course_id", None)
        existing = Course.query.filter_by(course_code=field.data).first()
        if existing and (course_id is None or existing.id != course_id):
            raise ValidationError("This course code already exists.")


class ClassForm(FlaskForm):
    """Form for adding and editing classes."""

    class_name = StringField(
        "Class Name",
        validators=[DataRequired(message="Class name is required.")],
        render_kw={"placeholder": "e.g. Section A"},
    )
    semester = StringField(
        "Semester",
        validators=[DataRequired(message="Semester is required.")],
        render_kw={"placeholder": "e.g. Fall 2024"},
    )
    course_id = SelectField(
        "Course",
        validators=[DataRequired(message="Please select a course.")],
        coerce=int,
    )
    submit = SubmitField("Save Class")


class SubjectForm(FlaskForm):
    """Form for adding and editing subjects."""

    subject_name = StringField(
        "Subject Name",
        validators=[DataRequired(message="Subject name is required.")],
        render_kw={"placeholder": "e.g. Database Systems"},
    )
    subject_code = StringField(
        "Subject Code",
        validators=[DataRequired(message="Subject code is required.")],
        render_kw={"placeholder": "e.g. DB101"},
    )
    course_id = SelectField(
        "Course",
        validators=[DataRequired(message="Please select a course.")],
        coerce=int,
    )
    submit = SubmitField("Save Subject")

    def validate_subject_code(self, field):
        """Ensure subject code is unique (except for the current subject being edited)."""
        subject_id = getattr(self, "subject_id", None)
        existing = Subject.query.filter_by(subject_code=field.data).first()
        if existing and (subject_id is None or existing.id != subject_id):
            raise ValidationError("This subject code already exists.")


class StudentForm(FlaskForm):
    """Form for adding and editing students."""

    student_id = StringField(
        "Student ID",
        validators=[DataRequired(message="Student ID is required.")],
        render_kw={"placeholder": "e.g. S001"},
    )
    full_name = StringField(
        "Full Name",
        validators=[DataRequired(message="Full name is required.")],
        render_kw={"placeholder": "e.g. John Doe"},
    )
    email = StringField(
        "Email",
        validators=[
            DataRequired(message="Email is required."),
            Email(message="Please enter a valid email address."),
        ],
        render_kw={"placeholder": "e.g. john@example.com"},
    )
    class_id = SelectField(
        "Class",
        validators=[DataRequired(message="Please select a class.")],
        coerce=int,
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(message="Password is required.")],
        render_kw={"placeholder": "••••••••"},
    )
    submit = SubmitField("Save Student")

    def validate_student_id(self, field):
        """Ensure student ID is unique (except for the current student being edited)."""
        student_id = getattr(self, "student_id_attr", None)
        existing = Student.query.filter_by(student_id=field.data).first()
        if existing and (student_id is None or existing.id != student_id):
            raise ValidationError("This student ID already exists.")

    def validate_email(self, field):
        """Ensure email is unique (except for the current student being edited)."""
        student_id = getattr(self, "student_id_attr", None)
        existing = Student.query.filter_by(email=field.data).first()
        if existing and (student_id is None or existing.id != student_id):
            raise ValidationError("This email is already registered.")