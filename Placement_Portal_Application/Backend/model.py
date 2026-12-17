from datetime import datetime

from flask_security import RoleMixin, SQLAlchemyUserDatastore, UserMixin
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

DRIVE_STATUSES = ("pending", "accepted", "rejected")
APPLICATION_STATUSES = ("pending", "shortlist", "accepted", "reject")
GENDERS = ("Male", "Female", "Other")

user_roles = db.Table(
    "user_roles",
    db.Column("user_id", db.Integer, db.ForeignKey("user.id"), primary_key=True),
    db.Column("role_id", db.Integer, db.ForeignKey("role.id"), primary_key=True),
)


class User(db.Model, UserMixin):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    fs_uniquifier = db.Column(db.String(64), unique=True, nullable=False)
    active = db.Column(db.Boolean, default=True, nullable=False)

    roles = db.relationship("Role", secondary=user_roles, back_populates="users")
    student_info = db.relationship(
        "Student", back_populates="credentials", uselist=False, cascade="all, delete-orphan"
    )
    company_info = db.relationship(
        "Company", back_populates="credentials", uselist=False, cascade="all, delete-orphan"
    )

    def primary_role(self):
        return self.roles[0].name if self.roles else None

    def __repr__(self):
        return f"<User {self.email}>"


class Role(db.Model, RoleMixin):
    __tablename__ = "role"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.String(255), nullable=False, default="")

    users = db.relationship("User", secondary=user_roles, back_populates="roles")


class Student(db.Model):
    __tablename__ = "student"

    id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(80), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    state = db.Column(db.String(80), nullable=False)
    city = db.Column(db.String(80), nullable=False)
    pin = db.Column(db.String(10), nullable=False)
    roll_number = db.Column(db.String(40), unique=True, nullable=False)
    cgpa = db.Column(db.Float, nullable=False)
    github_link = db.Column(db.String(255), nullable=True)
    linkdln_link = db.Column(db.String(255), nullable=True)
    branch = db.Column(db.String(80), nullable=True)
    batch = db.Column(db.String(20), nullable=False)
    experience = db.Column(db.Integer, nullable=False, default=0)
    age = db.Column(db.Integer, nullable=False)
    contact = db.Column(db.String(20), unique=True, nullable=False)
    is_blocked = db.Column(db.Boolean, default=False, nullable=False)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), unique=True)
    credentials = db.relationship("User", back_populates="student_info")
    application = db.relationship(
        "Application", back_populates="student_info", cascade="all, delete-orphan"
    )

    def info(self):
        return {
            "id": self.id,
            "User Name": self.user_name,
            "Email": self.credentials.email if self.credentials else None,
            "Roll Number": self.roll_number,
            "Batch": self.batch,
            "Branch": self.branch,
            "CGPA": self.cgpa,
            "Gender": self.gender,
            "State": self.state,
            "Contact": self.contact,
            "Action": self.is_blocked,
        }

    def profile(self):
        return {
            "id": self.id,
            "User Name": self.user_name,
            "Name": self.name,
            "Email": self.credentials.email if self.credentials else None,
            "Gender": self.gender,
            "Age": self.age,
            "Roll Number": self.roll_number,
            "Batch": self.batch,
            "Branch": self.branch,
            "CGPA": self.cgpa,
            "Experience": self.experience,
            "State": self.state,
            "City": self.city,
            "Pin": self.pin,
            "Contact": self.contact,
            "GitHub": self.github_link,
            "LinkedIn": self.linkdln_link,
            "Blocked Status": self.is_blocked,
        }

    def download(self):
        return self.profile()

    def __repr__(self):
        return f"<Student {self.user_name}>"


class Company(db.Model):
    __tablename__ = "company"

    id = db.Column(db.Integer, primary_key=True)
    company_name = db.Column(db.String(150), unique=True, nullable=False)
    company_type = db.Column(db.String(80), nullable=False)
    company_description = db.Column(db.Text, nullable=False)
    company_location = db.Column(db.String(150), nullable=False)
    company_website = db.Column(db.String(255), nullable=True)
    company_hr = db.Column(db.String(120), nullable=False)
    company_hr_contact = db.Column(db.String(20), unique=True, nullable=False)
    is_verified = db.Column(db.Boolean, default=False, nullable=False)
    is_blocked = db.Column(db.Boolean, default=False, nullable=False)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), unique=True)
    credentials = db.relationship("User", back_populates="company_info")
    drive = db.relationship(
        "PlacementDrive", back_populates="company_info", cascade="all, delete-orphan"
    )

    def info(self):
        return {
            "id": self.id,
            "Company Name": self.company_name,
            "Type": self.company_type,
            "Location": self.company_location,
            "HR Name": self.company_hr,
            "HR Email": self.credentials.email if self.credentials else None,
            "HR Contact": self.company_hr_contact,
            "Action": self.is_blocked,
            "Verified": self.is_verified,
        }

    def profile(self):
        return {
            "id": self.id,
            "Company Name": self.company_name,
            "Type": self.company_type,
            "Description": self.company_description,
            "Website": self.company_website,
            "Location": self.company_location,
            "HR Name": self.company_hr,
            "HR Email": self.credentials.email if self.credentials else None,
            "HR Contact": self.company_hr_contact,
            "Blocked Status": self.is_blocked,
            "Verified": self.is_verified,
        }

    def download(self):
        return self.profile()

    def __repr__(self):
        return f"<Company {self.company_name}>"


class PlacementDrive(db.Model):
    __tablename__ = "placement_drive"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    job_type = db.Column(db.String(80), nullable=False)
    location = db.Column(db.String(150), nullable=False)
    eligibility_cgpa = db.Column(db.Float, nullable=False)
    skill_required = db.Column(db.String(255), nullable=False)
    salary = db.Column(db.Float, nullable=False)
    created_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    deadline = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(20), default="pending", nullable=False)

    company_id = db.Column(db.Integer, db.ForeignKey("company.id"), nullable=False)
    company_info = db.relationship("Company", back_populates="drive")
    application = db.relationship(
        "Application", back_populates="drive", cascade="all, delete-orphan"
    )

    def info(self):
        return {
            "id": self.id,
            "Company Name": self.company_info.company_name if self.company_info else None,
            "Title": self.title,
            "Description": self.description,
            "Job Type": self.job_type,
            "Location": self.location,
            "Eligibility CGPA": self.eligibility_cgpa,
            "Skill Required": self.skill_required,
            "Salary": self.salary,
            "Created Date": self.created_date.strftime("%Y-%m-%d"),
            "Deadline": self.deadline.strftime("%Y-%m-%d"),
            "Total Application": len(self.application),
            "Status": self.status,
        }

    def download(self):
        return self.info()

    def __repr__(self):
        return f"<PlacementDrive {self.title}>"


class Application(db.Model):
    __tablename__ = "application"
    __table_args__ = (
        db.UniqueConstraint("student_id", "drive_id", name="uq_application_student_drive"),
    )

    id = db.Column(db.Integer, primary_key=True)
    applied_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    status = db.Column(db.String(20), default="pending", nullable=False)

    student_id = db.Column(db.Integer, db.ForeignKey("student.id"), nullable=False)
    drive_id = db.Column(db.Integer, db.ForeignKey("placement_drive.id"), nullable=False)
    student_info = db.relationship("Student", back_populates="application")
    drive = db.relationship("PlacementDrive", back_populates="application")

    def info(self):
        return {
            "id": self.id,
            "Title": self.drive.title,
            "Company Name": self.drive.company_info.company_name,
            "Job Type": self.drive.job_type,
            "Location": self.drive.location,
            "Eligibility CGPA": self.drive.eligibility_cgpa,
            "Skill Required": self.drive.skill_required,
            "Salary": self.drive.salary,
            "Deadline": self.drive.deadline.strftime("%Y-%m-%d"),
            "Applied Date": self.applied_date.strftime("%Y-%m-%d"),
            "Student Name": self.student_info.user_name,
            "Roll Number": self.student_info.roll_number,
            "Branch": self.student_info.branch,
            "Batch": self.student_info.batch,
            "Experience": self.student_info.experience,
            "CGPA": self.student_info.cgpa,
            "Contact": self.student_info.contact,
            "Student_ID": self.student_info.id,
            "Status": self.status,
        }

    def __repr__(self):
        return f"<Application {self.id} {self.status}>"


user_datastore = SQLAlchemyUserDatastore(db, User, Role)
