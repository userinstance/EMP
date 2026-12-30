from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()


class User(db.Model, UserMixin):
    __tablename__ = "user"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    username = db.Column(db.String(50), nullable=False, unique=True)
    email = db.Column(db.String(50), nullable=False, unique=True)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(50), nullable=False)


class Course(db.Model):
    __tablename__ = "course"
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(50), nullable=False, unique=True)
    name = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(500), nullable=False)
    status = db.Column(db.String(50))


class Examination(db.Model):
    __tablename__ = "examination"
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.ForeignKey("course.id"), nullable=False)
    examiner_id = db.Column(db.ForeignKey("user.id"), nullable=False)
    name = db.Column(db.String(50), nullable=False)
    type = db.Column(db.String(50), nullable=False)
    duration = db.Column(db.Integer, nullable=False)
    max_marks = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="draft")
    slot_creation_start = db.Column(db.DateTime, nullable=False)
    slot_creation_end = db.Column(db.DateTime, nullable=False)
    booking_start = db.Column(db.DateTime, nullable=False)
    booking_end = db.Column(db.DateTime, nullable=False)

    course = db.relationship("Course", backref="examination")
    examiner = db.relationship("User", backref="examinations")


class Rubrics(db.Model):
    __tablename__ = "rubrics"
    id = db.Column(db.Integer, primary_key=True)
    examination_id = db.Column(db.ForeignKey("examination.id"), nullable=False)
    criterion = db.Column(db.String(1000), nullable=False)
    max_marks = db.Column(db.Integer, nullable=False)
    weightage = db.Column(db.Integer, nullable=False)

    examination = db.relationship("Examination", backref="rubrics")


class Slots(db.Model):
    __tablename__ = "slots"
    id = db.Column(db.Integer, primary_key=True)
    examination_id = db.Column(db.ForeignKey("examination.id"), nullable=False)
    examiner_id = db.Column(db.ForeignKey("user.id"), nullable=False)
    date = db.Column(db.Date, nullable=False)
    start_time = db.Column(db.Time, nullable=False)
    end_time = db.Column(db.Time, nullable=False)
    capacity = db.Column(db.Integer, nullable=False)

    examination = db.relationship("Examination", backref="slots")
    user = db.relationship("User", backref="slots")


class Booking(db.Model):
    __tablename__ = "booking"
    id = db.Column(db.Integer, primary_key=True)
    slot_id = db.Column(db.ForeignKey("slots.id"), nullable=False)
    student_id = db.Column(db.ForeignKey("user.id"), nullable=False)
    booking_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(50), nullable=False)

    user = db.relationship("User", backref="booking")
    slots = db.relationship("Slots", backref="booking")


class Evaluation(db.Model):
    __tablename__ = "evaluation"
    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.ForeignKey("booking.id"), nullable=False, unique=True)
    marks = db.Column(db.Integer, nullable=False)
    remarks = db.Column(db.String(1000), nullable=False)
    published = db.Column(db.Boolean, nullable=False)
