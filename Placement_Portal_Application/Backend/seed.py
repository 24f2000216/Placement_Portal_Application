"""Populate the database with demo data for the Placement Portal.

Usage:
    python seed.py            # seed only when the database is empty
    python seed.py --reset    # drop all tables and recreate the demo data

Demo accounts (all passwords are shown in the README):

    Admin    admin@portal.local          / Admin@12345
    Student  aarav.mehta@student.local   / Student@123
    Company  nova.tech@company.local     / Company@123
"""

import sys
from datetime import datetime, timedelta

from flask_security.utils import hash_password

from app import app
from model import (
    Application,
    Company,
    PlacementDrive,
    Role,
    Student,
    User,
    db,
)

NOW = datetime.utcnow()

STUDENTS = [
    {
        "user_name": "aarav.mehta",
        "name": "Aarav Mehta",
        "email": "aarav.mehta@student.local",
        "gender": "Male",
        "age": 21,
        "roll_number": "21CSE001",
        "branch": "Computer Science",
        "batch": "2021-2025",
        "cgpa": 9.1,
        "experience": 2,
        "state": "Karnataka",
        "city": "Bengaluru",
        "pin": "560001",
        "contact": "9876500001",
        "github_link": "https://github.com/aaravmehta",
        "linkdln_link": "https://linkedin.com/in/aaravmehta",
    },
    {
        "user_name": "priya.sharma",
        "name": "Priya Sharma",
        "email": "priya.sharma@student.local",
        "gender": "Female",
        "age": 22,
        "roll_number": "21IT014",
        "branch": "Information Technology",
        "batch": "2021-2025",
        "cgpa": 8.4,
        "experience": 1,
        "state": "Maharashtra",
        "city": "Pune",
        "pin": "411001",
        "contact": "9876500002",
        "github_link": "https://github.com/priyasharma",
        "linkdln_link": "",
    },
    {
        "user_name": "rohan.verma",
        "name": "Rohan Verma",
        "email": "rohan.verma@student.local",
        "gender": "Male",
        "age": 21,
        "roll_number": "21ECE022",
        "branch": "Electronics",
        "batch": "2021-2025",
        "cgpa": 7.6,
        "experience": 0,
        "state": "Delhi",
        "city": "New Delhi",
        "pin": "110001",
        "contact": "9876500003",
        "github_link": "",
        "linkdln_link": "",
    },
    {
        "user_name": "sneha.iyer",
        "name": "Sneha Iyer",
        "email": "sneha.iyer@student.local",
        "gender": "Female",
        "age": 20,
        "roll_number": "21CSE045",
        "branch": "Computer Science",
        "batch": "2021-2025",
        "cgpa": 8.9,
        "experience": 3,
        "state": "Tamil Nadu",
        "city": "Chennai",
        "pin": "600001",
        "contact": "9876500004",
        "github_link": "https://github.com/snehaiyer",
        "linkdln_link": "https://linkedin.com/in/snehaiyer",
    },
    {
        "user_name": "kabir.singh",
        "name": "Kabir Singh",
        "email": "kabir.singh@student.local",
        "gender": "Male",
        "age": 22,
        "roll_number": "21MEO009",
        "branch": "Mechanical",
        "batch": "2021-2025",
        "cgpa": 6.8,
        "experience": 0,
        "state": "Punjab",
        "city": "Ludhiana",
        "pin": "141001",
        "contact": "9876500005",
        "github_link": "",
        "linkdln_link": "",
    },
]

COMPANIES = [
    {
        "company_name": "NovaTech Solutions",
        "email": "nova.tech@company.local",
        "company_type": "Product",
        "company_description": (
            "NovaTech builds cloud-native products for logistics teams. "
            "The engineering team works across React, Node.js and AWS."
        ),
        "company_location": "Bengaluru, Karnataka",
        "company_website": "https://novatech.example.com",
        "company_hr": "Ishita Rao",
        "company_hr_contact": "9800000001",
        "is_verified": True,
    },
    {
        "company_name": "Quantum Labs",
        "email": "quantum.labs@company.local",
        "company_type": "Research & Development",
        "company_description": (
            "Quantum Labs applies machine learning to healthcare imaging "
            "and partners with hospitals across India."
        ),
        "company_location": "Hyderabad, Telangana",
        "company_website": "https://quantumlabs.example.com",
        "company_hr": "Vikram Nair",
        "company_hr_contact": "9800000002",
        "is_verified": True,
    },
    {
        "company_name": "Horizon Finance",
        "email": "horizon.finance@company.local",
        "company_type": "Fintech",
        "company_description": (
            "Horizon Finance builds inclusive lending products and a "
            "high-throughput payments platform used by 4 million customers."
        ),
        "company_location": "Mumbai, Maharashtra",
        "company_website": "https://horizonfinance.example.com",
        "company_hr": "Meera Joshi",
        "company_hr_contact": "9800000003",
        "is_verified": True,
    },
    {
        "company_name": "Skyline Media",
        "email": "skyline.media@company.local",
        "company_type": "Media",
        "company_description": (
            "Skyline Media is a digital storytelling studio focused on "
            "brand campaigns and creator partnerships."
        ),
        "company_location": "Gurugram, Haryana",
        "company_website": "https://skylinemedia.example.com",
        "company_hr": "Aditya Bose",
        "company_hr_contact": "9800000004",
        "is_verified": False,
    },
]

DRIVES = [
    {
        "company": "NovaTech Solutions",
        "title": "Full Stack Developer",
        "description": (
            "Design and ship features across our React frontend and "
            "Node.js services. You will own a product area end to end."
        ),
        "job_type": "Full Time",
        "location": "Bengaluru",
        "eligibility_cgpa": 8.0,
        "skill_required": "JavaScript, React, Node.js, SQL",
        "salary": 1200000,
        "deadline_days": 30,
        "status": "accepted",
    },
    {
        "company": "NovaTech Solutions",
        "title": "Data Analyst Intern",
        "description": (
            "Work with the growth team to build dashboards, write SQL "
            "queries and turn product data into decisions."
        ),
        "job_type": "Internship",
        "location": "Remote",
        "eligibility_cgpa": 7.5,
        "skill_required": "SQL, Python, Excel, Data Visualisation",
        "salary": 30000,
        "deadline_days": 45,
        "status": "accepted",
    },
    {
        "company": "Quantum Labs",
        "title": "Machine Learning Engineer",
        "description": (
            "Train and deploy vision models for medical imaging. "
            "Comfort with PyTorch and Linux is expected."
        ),
        "job_type": "Full Time",
        "location": "Hyderabad",
        "eligibility_cgpa": 8.5,
        "skill_required": "Python, PyTorch, Docker, Computer Vision",
        "salary": 1500000,
        "deadline_days": 21,
        "status": "accepted",
    },
    {
        "company": "Horizon Finance",
        "title": "Backend Engineer",
        "description": (
            "Build reliable payment APIs in Python and Go. "
            "You will work on latency-sensitive services and data pipelines."
        ),
        "job_type": "Full Time",
        "location": "Mumbai",
        "eligibility_cgpa": 7.8,
        "skill_required": "Python, PostgreSQL, Docker, REST APIs",
        "salary": 1350000,
        "deadline_days": 40,
        "status": "accepted",
    },
    {
        "company": "Quantum Labs",
        "title": "QA Automation Engineer",
        "description": (
            "Own the test automation suite for our ML platform and "
            "help the team ship confidently."
        ),
        "job_type": "Full Time",
        "location": "Hyderabad",
        "eligibility_cgpa": 7.0,
        "skill_required": "Python, Pytest, Selenium, CI/CD",
        "salary": 900000,
        "deadline_days": 25,
        "status": "pending",
    },
    {
        "company": "Skyline Media",
        "title": "Content Strategist",
        "description": (
            "Plan and write campaigns for our consumer brand partners."
        ),
        "job_type": "Full Time",
        "location": "Gurugram",
        "eligibility_cgpa": 6.5,
        "skill_required": "Copywriting, Social Media, Analytics",
        "salary": 750000,
        "deadline_days": 35,
        "status": "pending",
    },
]

APPLICATIONS = [
    ("aarav.mehta", "Full Stack Developer", "accepted"),
    ("aarav.mehta", "Machine Learning Engineer", "shortlist"),
    ("priya.sharma", "Full Stack Developer", "shortlist"),
    ("priya.sharma", "Backend Engineer", "accepted"),
    ("rohan.verma", "Backend Engineer", "reject"),
    ("sneha.iyer", "Machine Learning Engineer", "pending"),
    ("kabir.singh", "Backend Engineer", "pending"),
]


def _role(name):
    role = Role.query.filter_by(name=name).first()
    if not role:
        raise RuntimeError(f"Role {name!r} is missing. Run app.py first.")
    return role


def _ensure_user(email, password, role_name):
    user = User.query.filter_by(email=email).first()
    if user:
        return user
    user = User(
        email=email,
        password=hash_password(password),
        active=True,
        fs_uniquifier=email,
        roles=[_role(role_name)],
    )
    db.session.add(user)
    db.session.flush()
    return user


def seed():
    _ensure_user(app.config["ADMIN_EMAIL"].lower(), app.config["ADMIN_PASSWORD"], "Admin")

    students = {}
    for item in STUDENTS:
        user = _ensure_user(item["email"], "Student@123", "Student")
        student = Student.query.filter_by(user_name=item["user_name"]).first()
        if not student:
            student = Student(
                user_name=item["user_name"],
                name=item["name"],
                gender=item["gender"],
                age=item["age"],
                roll_number=item["roll_number"],
                branch=item["branch"],
                batch=item["batch"],
                cgpa=item["cgpa"],
                experience=item["experience"],
                state=item["state"],
                city=item["city"],
                pin=item["pin"],
                contact=item["contact"],
                github_link=item["github_link"],
                linkdln_link=item["linkdln_link"],
                credentials=user,
            )
            db.session.add(student)
        students[item["user_name"]] = student

    companies = {}
    for item in COMPANIES:
        user = _ensure_user(item["email"], "Company@123", "Company")
        company = Company.query.filter_by(company_name=item["company_name"]).first()
        if not company:
            company = Company(
                company_name=item["company_name"],
                company_type=item["company_type"],
                company_description=item["company_description"],
                company_location=item["company_location"],
                company_website=item["company_website"],
                company_hr=item["company_hr"],
                company_hr_contact=item["company_hr_contact"],
                is_verified=item["is_verified"],
                credentials=user,
            )
            db.session.add(company)
        companies[item["company_name"]] = company

    drives = {}
    for item in DRIVES:
        company = companies[item["company"]]
        drive = PlacementDrive.query.filter_by(
            company_id=company.id, title=item["title"]
        ).first()
        if not drive:
            drive = PlacementDrive(
                title=item["title"],
                description=item["description"],
                job_type=item["job_type"],
                location=item["location"],
                eligibility_cgpa=item["eligibility_cgpa"],
                skill_required=item["skill_required"],
                salary=item["salary"],
                created_date=NOW - timedelta(days=5),
                deadline=NOW + timedelta(days=item["deadline_days"]),
                status=item["status"],
                company_id=company.id,
            )
            db.session.add(drive)
        drives[item["title"]] = drive

    db.session.flush()

    for username, drive_title, status in APPLICATIONS:
        student = students[username]
        drive = drives[drive_title]
        existing = Application.query.filter_by(
            student_id=student.id, drive_id=drive.id
        ).first()
        if not existing:
            db.session.add(
                Application(
                    student_id=student.id,
                    drive_id=drive.id,
                    status=status,
                    applied_date=NOW - timedelta(days=2),
                )
            )

    db.session.commit()


def reset_database():
    db.drop_all()
    db.create_all()
    for name, description in {
        "Admin": "The super user of the application with full access.",
        "Student": "A student of the institute who can apply for placement drives.",
        "Company": "A recruiting company that can publish placement drives.",
    }.items():
        db.session.add(Role(name=name, description=description))
    db.session.commit()


def main():
    reset = "--reset" in sys.argv
    with app.app_context():
        if reset:
            reset_database()
        elif User.query.count() > 0:
            print(
                "Database already contains data. Run `python seed.py --reset` "
                "to recreate the demo data."
            )
            return
        seed()
        print("Demo data ready.")
        print(f"  Admin   : {app.config['ADMIN_EMAIL']} / {app.config['ADMIN_PASSWORD']}")
        print("  Student : aarav.mehta@student.local / Student@123")
        print("  Company : nova.tech@company.local / Company@123")


if __name__ == "__main__":
    main()
