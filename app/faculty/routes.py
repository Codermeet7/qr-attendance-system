"""
Faculty routes.

Handles faculty dashboard and full CRUD operations for:
- Courses
- Classes
- Subjects
- Students

Only Faculty users can access these routes. Students receive a 403 Access Denied.
"""

from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
    request,
    abort,
)
from flask_login import login_required, current_user
from app.extensions import db, bcrypt
from app.faculty import faculty_bp
from app.faculty.forms import (
    CourseForm,
    ClassForm,
    SubjectForm,
    StudentForm,
)
from app.models import Course, Class, Subject, Student, Faculty


def faculty_required(f):
    """Decorator to restrict access to Faculty users only.

    If the current user is not authenticated or is a Student,
    returns a 403 Access Denied response.
    """
    from functools import wraps

    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            from flask_login import login_manager

            return login_manager.unauthorized()

        if not isinstance(current_user, Faculty):
            abort(403)

        return f(*args, **kwargs)

    return decorated_function


# ------------------------------------------------------------------
# Faculty Dashboard
# ------------------------------------------------------------------


@faculty_bp.route("/")
@login_required
@faculty_required
def dashboard():
    """Faculty dashboard with statistics cards."""
    total_courses = Course.query.count()
    total_classes = Class.query.count()
    total_subjects = Subject.query.count()
    total_students = Student.query.count()

    return render_template(
        "faculty/dashboard.html",
        total_courses=total_courses,
        total_classes=total_classes,
        total_subjects=total_subjects,
        total_students=total_students,
    )


# ------------------------------------------------------------------
# Course CRUD
# ------------------------------------------------------------------


@faculty_bp.route("/courses")
@login_required
@faculty_required
def courses():
    """List all courses with optional search."""
    search = request.args.get("search", "").strip()
    query = Course.query

    if search:
        query = query.filter(
            db.or_(
                Course.course_name.ilike(f"%{search}%"),
                Course.course_code.ilike(f"%{search}%"),
            )
        )

    courses = query.order_by(Course.course_name).all()
    return render_template("faculty/courses.html", courses=courses, search=search)


@faculty_bp.route("/courses/add", methods=["GET", "POST"])
@login_required
@faculty_required
def add_course():
    """Add a new course."""
    form = CourseForm()

    if form.validate_on_submit():
        course = Course(
            course_name=form.course_name.data,
            course_code=form.course_code.data,
            description=form.description.data or None,
        )
        db.session.add(course)
        db.session.commit()
        flash("Course added successfully!", "success")
        return redirect(url_for("faculty.courses"))

    return render_template("faculty/course_form.html", form=form, title="Add Course")


@faculty_bp.route("/courses/edit/<int:course_id>", methods=["GET", "POST"])
@login_required
@faculty_required
def edit_course(course_id):
    """Edit an existing course."""
    course = Course.query.get_or_404(course_id)
    form = CourseForm(obj=course)
    form.course_id = course_id

    if form.validate_on_submit():
        course.course_name = form.course_name.data
        course.course_code = form.course_code.data
        course.description = form.description.data or None
        db.session.commit()
        flash("Course updated successfully!", "success")
        return redirect(url_for("faculty.courses"))

    return render_template("faculty/course_form.html", form=form, title="Edit Course")


@faculty_bp.route("/courses/delete/<int:course_id>", methods=["POST"])
@login_required
@faculty_required
def delete_course(course_id):
    """Delete a course."""
    course = Course.query.get_or_404(course_id)
    db.session.delete(course)
    db.session.commit()
    flash("Course deleted successfully!", "success")
    return redirect(url_for("faculty.courses"))


# ------------------------------------------------------------------
# Class CRUD
# ------------------------------------------------------------------


@faculty_bp.route("/classes")
@login_required
@faculty_required
def classes():
    """List all classes with optional search."""
    search = request.args.get("search", "").strip()
    query = Class.query.join(Course)

    if search:
        query = query.filter(
            db.or_(
                Class.class_name.ilike(f"%{search}%"),
                Class.semester.ilike(f"%{search}%"),
                Course.course_name.ilike(f"%{search}%"),
            )
        )

    classes = query.order_by(Class.class_name).all()
    return render_template(
        "faculty/classes.html", classes=classes, search=search
    )


@faculty_bp.route("/classes/add", methods=["GET", "POST"])
@login_required
@faculty_required
def add_class():
    """Add a new class."""
    form = ClassForm()
    form.course_id.choices = [
        (c.id, f"{c.course_code} - {c.course_name}") for c in Course.query.all()
    ]

    if form.validate_on_submit():
        class_obj = Class(
            class_name=form.class_name.data,
            semester=form.semester.data,
            course_id=form.course_id.data,
        )
        db.session.add(class_obj)
        db.session.commit()
        flash("Class added successfully!", "success")
        return redirect(url_for("faculty.classes"))

    return render_template("faculty/class_form.html", form=form, title="Add Class")


@faculty_bp.route("/classes/edit/<int:class_id>", methods=["GET", "POST"])
@login_required
@faculty_required
def edit_class(class_id):
    """Edit an existing class."""
    class_obj = Class.query.get_or_404(class_id)
    form = ClassForm(obj=class_obj)
    form.course_id.choices = [
        (c.id, f"{c.course_code} - {c.course_name}") for c in Course.query.all()
    ]

    if form.validate_on_submit():
        class_obj.class_name = form.class_name.data
        class_obj.semester = form.semester.data
        class_obj.course_id = form.course_id.data
        db.session.commit()
        flash("Class updated successfully!", "success")
        return redirect(url_for("faculty.classes"))

    return render_template("faculty/class_form.html", form=form, title="Edit Class")


@faculty_bp.route("/classes/delete/<int:class_id>", methods=["POST"])
@login_required
@faculty_required
def delete_class(class_id):
    """Delete a class."""
    class_obj = Class.query.get_or_404(class_id)
    db.session.delete(class_obj)
    db.session.commit()
    flash("Class deleted successfully!", "success")
    return redirect(url_for("faculty.classes"))


# ------------------------------------------------------------------
# Subject CRUD
# ------------------------------------------------------------------


@faculty_bp.route("/subjects")
@login_required
@faculty_required
def subjects():
    """List all subjects with optional search."""
    search = request.args.get("search", "").strip()
    query = Subject.query.join(Course)

    if search:
        query = query.filter(
            db.or_(
                Subject.subject_name.ilike(f"%{search}%"),
                Subject.subject_code.ilike(f"%{search}%"),
                Course.course_name.ilike(f"%{search}%"),
            )
        )

    subjects = query.order_by(Subject.subject_name).all()
    return render_template(
        "faculty/subjects.html", subjects=subjects, search=search
    )


@faculty_bp.route("/subjects/add", methods=["GET", "POST"])
@login_required
@faculty_required
def add_subject():
    """Add a new subject."""
    form = SubjectForm()
    form.course_id.choices = [
        (c.id, f"{c.course_code} - {c.course_name}") for c in Course.query.all()
    ]

    if form.validate_on_submit():
        subject = Subject(
            subject_name=form.subject_name.data,
            subject_code=form.subject_code.data,
            course_id=form.course_id.data,
        )
        db.session.add(subject)
        db.session.commit()
        flash("Subject added successfully!", "success")
        return redirect(url_for("faculty.subjects"))

    return render_template("faculty/subject_form.html", form=form, title="Add Subject")


@faculty_bp.route("/subjects/edit/<int:subject_id>", methods=["GET", "POST"])
@login_required
@faculty_required
def edit_subject(subject_id):
    """Edit an existing subject."""
    subject = Subject.query.get_or_404(subject_id)
    form = SubjectForm(obj=subject)
    form.course_id.choices = [
        (c.id, f"{c.course_code} - {c.course_name}") for c in Course.query.all()
    ]
    form.subject_id = subject_id

    if form.validate_on_submit():
        subject.subject_name = form.subject_name.data
        subject.subject_code = form.subject_code.data
        subject.course_id = form.course_id.data
        db.session.commit()
        flash("Subject updated successfully!", "success")
        return redirect(url_for("faculty.subjects"))

    return render_template("faculty/subject_form.html", form=form, title="Edit Subject")


@faculty_bp.route("/subjects/delete/<int:subject_id>", methods=["POST"])
@login_required
@faculty_required
def delete_subject(subject_id):
    """Delete a subject."""
    subject = Subject.query.get_or_404(subject_id)
    db.session.delete(subject)
    db.session.commit()
    flash("Subject deleted successfully!", "success")
    return redirect(url_for("faculty.subjects"))


# ------------------------------------------------------------------
# Student CRUD
# ------------------------------------------------------------------


@faculty_bp.route("/students")
@login_required
@faculty_required
def students():
    """List all students with optional search."""
    search = request.args.get("search", "").strip()
    query = Student.query.join(Class)

    if search:
        query = query.filter(
            db.or_(
                Student.student_id.ilike(f"%{search}%"),
                Student.full_name.ilike(f"%{search}%"),
                Student.email.ilike(f"%{search}%"),
            )
        )

    students = query.order_by(Student.student_id).all()
    return render_template(
        "faculty/students.html", students=students, search=search
    )


@faculty_bp.route("/students/add", methods=["GET", "POST"])
@login_required
@faculty_required
def add_student():
    """Add a new student."""
    form = StudentForm()
    form.class_id.choices = [
        (c.id, f"{c.class_name} ({c.semester})") for c in Class.query.all()
    ]

    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode(
            "utf-8"
        )
        student = Student(
            student_id=form.student_id.data,
            full_name=form.full_name.data,
            email=form.email.data,
            password_hash=hashed_password,
            class_id=form.class_id.data,
        )
        db.session.add(student)
        db.session.commit()
        flash("Student added successfully!", "success")
        return redirect(url_for("faculty.students"))

    return render_template("faculty/student_form.html", form=form, title="Add Student")


@faculty_bp.route("/students/edit/<int:student_id>", methods=["GET", "POST"])
@login_required
@faculty_required
def edit_student(student_id):
    """Edit an existing student."""
    student = Student.query.get_or_404(student_id)
    form = StudentForm(obj=student)
    form.class_id.choices = [
        (c.id, f"{c.class_name} ({c.semester})") for c in Class.query.all()
    ]
    form.student_id_attr = student_id
    form.password.data = ""

    if form.validate_on_submit():
        student.student_id = form.student_id.data
        student.full_name = form.full_name.data
        student.email = form.email.data
        student.class_id = form.class_id.data

        if form.password.data:
            student.password_hash = bcrypt.generate_password_hash(
                form.password.data
            ).decode("utf-8")

        db.session.commit()
        flash("Student updated successfully!", "success")
        return redirect(url_for("faculty.students"))

    return render_template("faculty/student_form.html", form=form, title="Edit Student")


@faculty_bp.route("/students/delete/<int:student_id>", methods=["POST"])
@login_required
@faculty_required
def delete_student(student_id):
    """Delete a student."""
    student = Student.query.get_or_404(student_id)
    db.session.delete(student)
    db.session.commit()
    flash("Student deleted successfully!", "success")
    return redirect(url_for("faculty.students"))