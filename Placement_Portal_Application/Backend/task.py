import time
from datetime import datetime

from flask_mail import Message

from celery_setup import celery
from extension import mail
from model import Application, Company, PlacementDrive, Student, User


# ---------------------------------------------------------------------------
# Task execution helpers
# ---------------------------------------------------------------------------

_worker_state = {"checked_at": 0.0, "available": False}


def celery_worker_available():
    """Return True when at least one Celery worker answers a ping.

    The answer is cached for a few seconds so dashboard requests are not
    slowed down when no worker is running.
    """
    now = time.monotonic()
    if now - _worker_state["checked_at"] < 10:
        return _worker_state["available"]
    try:
        replies = celery.control.ping(timeout=0.25)
        available = bool(replies)
    except Exception:
        available = False
    _worker_state["checked_at"] = now
    _worker_state["available"] = available
    return available


def run_read_task(task, *args):
    """Run a read-only task asynchronously when possible, synchronously otherwise.

    This keeps dashboards usable when Redis/Celery is not running, which is
    common for local demos.
    """
    if celery_worker_available():
        try:
            return task.delay(*args).get(timeout=8)
        except Exception:
            pass
    return task.apply(args=args).get()


def dispatch_email(task, *args):
    """Queue a notification without letting email failures break the request.

    Never block the calling request on the broker/mailer. When a worker is not
    available the task still runs synchronously so verification/status emails
    are not silently lost, but mail errors themselves are always swallowed.
    """
    try:
        task.delay(*args)
    except Exception:
        try:
            task.apply(args=args)
        except Exception:
            pass


def _send(subject, body, recipients):
    if not recipients or not recipients[0]:
        return
    try:
        mail.send(Message(subject=subject, body=body, recipients=recipients))
    except Exception:
        # Email is a best-effort side effect. Never break a background task.
        pass


# ---------------------------------------------------------------------------
# Weekly reports
# ---------------------------------------------------------------------------


@celery.task(bind=True)
def admin_weekly_report(self):
    applications = Application.query.all()
    total_students = Student.query.count()
    total_companies = Company.query.count()
    total_drives = PlacementDrive.query.count()
    accepted = sum(1 for a in applications if a.status == "accepted")
    pending = sum(1 for a in applications if a.status == "pending")
    rejected = sum(1 for a in applications if a.status == "reject")
    shortlist = sum(1 for a in applications if a.status == "shortlist")
    student_above9 = sum(1 for student in Student.query.all() if student.cgpa > 9)

    body = f"""
Hello Admin,

Here is your weekly placement portal report:

Total Students        : {total_students}
Total Companies       : {total_companies}
Total Drives          : {total_drives}
Total Applications    : {len(applications)}
Accepted Students     : {accepted}
Rejected Students     : {rejected}
Pending Students      : {pending}
Shortlisted Students  : {shortlist}
Students Above 9 CGPA : {student_above9}

Have a great week!
Placement Portal Team
"""
    admin = User.query.filter(User.roles.any(name="Admin")).first()
    if admin:
        _send("Weekly Placement Report - For Admin", body, [admin.email])
    return {"status_code": 0}


@celery.task(bind=True)
def student_weekly_report(self):
    for student in Student.query.all():
        eligible_drives = [
            drive
            for drive in PlacementDrive.query.filter_by(status="accepted")
            if drive.eligibility_cgpa <= student.cgpa
        ]
        my_applications = len(student.application)
        accepted = sum(1 for a in student.application if a.status == "accepted")
        pending = sum(1 for a in student.application if a.status == "pending")

        body = f"""
Hello {student.user_name},

Here is your weekly placement update:

Drives you are eligible for : {len(eligible_drives)}
Your Total Applications     : {my_applications}
Accepted                    : {accepted}
Pending                     : {pending}

Keep applying and good luck!
Placement Portal Team
"""
        _send(
            "Your Weekly Placement Update",
            body,
            [student.credentials.email if student.credentials else None],
        )
    return {"status_code": 0}


@celery.task(bind=True)
def company_weekly_report(self):
    for company in Company.query.all():
        total_drives = len(company.drive)
        total_applications = sum(len(drive.application) for drive in company.drive)
        accepted = sum(
            1
            for drive in company.drive
            for application in drive.application
            if application.status == "accepted"
        )
        body = f"""
Hello {company.company_name} HR Team,

Here is your weekly recruitment summary:

Your Total Drives            : {total_drives}
Total Applications Received  : {total_applications}
Students Accepted            : {accepted}

Thank you for using our Placement Portal!
- Placement Portal Team
"""
        _send(
            "Weekly Recruitment Report",
            body,
            [company.credentials.email if company.credentials else None],
        )
    return {"status_code": 0}


# ---------------------------------------------------------------------------
# Transactional emails
# ---------------------------------------------------------------------------


@celery.task(bind=True)
def student_shortlisted(self, user_id, company_name):
    user = User.query.get(user_id)
    if user and user.student_info:
        _send(
            f"Congratulations! You are shortlisted for {company_name}",
            (
                f"Hello {user.student_info.user_name},\n\n"
                f"You have been shortlisted for the next round with {company_name}. "
                "Please check the portal for further details."
            ),
            [user.email],
        )
    return {"status_code": 0}


@celery.task(bind=True)
def student_selected(self, user_id, company_name):
    user = User.query.get(user_id)
    if user and user.student_info:
        _send(
            f"Placement Offer: {company_name}",
            (
                f"Great news {user.student_info.user_name}!\n\n"
                f"You have been officially selected by {company_name}. "
                "Congratulations on your placement!"
            ),
            [user.email],
        )
    return {"status_code": 0}


@celery.task(bind=True)
def student_rejected(self, user_id, company_name):
    user = User.query.get(user_id)
    if user and user.student_info:
        _send(
            f"Application update from {company_name}",
            (
                f"Hello {user.student_info.user_name},\n\n"
                f"Your application with {company_name} was not selected this time. "
                "Keep applying - more drives are on the way."
            ),
            [user.email],
        )
    return {"status_code": 0}


@celery.task(bind=True)
def company_verified(self, user_id):
    user = User.query.get(user_id)
    if user and user.company_info:
        _send(
            "Company verified",
            (
                f"Hello {user.company_info.company_name},\n\n"
                "Your company has been verified. You can now publish placement drives."
            ),
            [user.email],
        )
    return {"status_code": 0}


@celery.task(bind=True)
def company_drive_accepted(self, user_id, drive_name):
    user = User.query.get(user_id)
    if user and user.company_info:
        _send(
            "Placement drive approved",
            (
                f"Hello {user.company_info.company_name},\n\n"
                f"Your placement drive '{drive_name}' has been approved and is now visible to students."
            ),
            [user.email],
        )
    return {"status_code": 0}


@celery.task(bind=True)
def company_drive_rejected(self, user_id, drive_name):
    user = User.query.get(user_id)
    if user and user.company_info:
        _send(
            "Placement drive needs changes",
            (
                f"Hello {user.company_info.company_name},\n\n"
                f"Your placement drive '{drive_name}' was not approved. "
                "Please review the details and submit again."
            ),
            [user.email],
        )
    return {"status_code": 0}


# ---------------------------------------------------------------------------
# Dashboard / analytics tasks
# ---------------------------------------------------------------------------


def _status_counts(applications):
    keys = ["pending", "shortlist", "accepted", "reject"]
    counts = {key: 0 for key in keys}
    for application in applications:
        if application.status in counts:
            counts[application.status] += 1
    return {"labels": keys, "values": [counts[key] for key in keys]}


@celery.task(bind=True)
def student_dashboard_data(self, user_id):
    user = User.query.get(user_id)
    student = user.student_info if user else None
    if not student:
        return {"chart_1": {"labels": [], "values": []}, "chart_2": {"labels": [], "values": []},
                "chart_3": {"labels": [], "values": []}, "chart_4": {"labels": [], "values": []},
                "Cards": {}}

    applications = student.application
    applied_ids = {application.drive_id for application in applications}
    today = datetime.now().date()

    job_types = {}
    for application in applications:
        job_types[application.drive.job_type] = job_types.get(application.drive.job_type, 0) + 1

    eligible = [
        drive
        for drive in PlacementDrive.query.filter_by(status="accepted")
        if drive.id not in applied_ids
        and drive.deadline.date() >= today
        and drive.eligibility_cgpa <= student.cgpa
    ]
    drive_types = {}
    for drive in eligible:
        drive_types[drive.job_type] = drive_types.get(drive.job_type, 0) + 1

    cgpa_buckets = {"0-6": 0, "6-7": 0, "7-8": 0, "8-9": 0, "9-10": 0}
    for drive in eligible:
        cgpa = drive.eligibility_cgpa
        if cgpa < 6:
            cgpa_buckets["0-6"] += 1
        elif cgpa < 7:
            cgpa_buckets["6-7"] += 1
        elif cgpa < 8:
            cgpa_buckets["7-8"] += 1
        elif cgpa < 9:
            cgpa_buckets["8-9"] += 1
        else:
            cgpa_buckets["9-10"] += 1

    cards = {
        "Total Companies": Company.query.filter_by(is_verified=True, is_blocked=False).count(),
        "Total Drive": PlacementDrive.query.filter_by(status="accepted").count(),
        "Branch": student.branch or "-",
        "CGPA": student.cgpa,
    }
    return {
        "chart_1": _status_counts(applications),
        "chart_2": {"labels": list(job_types.keys()), "values": list(job_types.values())},
        "chart_3": {"labels": list(drive_types.keys()), "values": list(drive_types.values())},
        "chart_4": {"labels": list(cgpa_buckets.keys()), "values": list(cgpa_buckets.values())},
        "Cards": cards,
    }


@celery.task(bind=True)
def company_dashboard_data(self, user_id):
    user = User.query.get(user_id)
    company = user.company_info if user else None
    empty = {
        "chart_1": {"labels": [], "values": []},
        "chart_2": {"labels": [], "values": []},
        "chart_3": {"labels": [], "values": []},
        "chart_4": {"labels": [], "values": []},
        "Cards": {},
    }
    if not company:
        return empty

    drives = company.drive
    applications = [application for drive in drives for application in drive.application]

    applications_per_drive = {drive.title: len(drive.application) for drive in drives}
    job_types = {}
    for application in applications:
        job_types[application.drive.job_type] = job_types.get(application.drive.job_type, 0) + 1

    drive_status = {"pending": 0, "accepted": 0, "rejected": 0}
    for drive in drives:
        if drive.status in drive_status:
            drive_status[drive.status] += 1

    cards = {
        "Total Drives": len(drives),
        "Total Applications": len(applications),
        "Shortlisted Application": sum(1 for a in applications if a.status == "shortlist"),
        "Selected Application": sum(1 for a in applications if a.status == "accepted"),
    }
    return {
        "chart_1": {"labels": list(applications_per_drive.keys()), "values": list(applications_per_drive.values())},
        "chart_2": {"labels": list(job_types.keys()), "values": list(job_types.values())},
        "chart_3": {"labels": list(drive_status.keys()), "values": list(drive_status.values())},
        "chart_4": _status_counts(applications),
        "Cards": cards,
    }


@celery.task(bind=True)
def admin_dashboard_data(self):
    drives = PlacementDrive.query.all()
    applications = Application.query.all()
    students = Student.query.all()

    applications_per_drive = {
        drive.title: len(drive.application) for drive in drives
    }

    branch_counts = {}
    for student in students:
        branch_counts[student.branch or "Unknown"] = branch_counts.get(student.branch or "Unknown", 0) + 1

    batch_counts = {}
    for student in students:
        batch_counts[student.batch] = batch_counts.get(student.batch, 0) + 1

    cards = {
        "Total Students": len(students),
        "Total Companies": Company.query.count(),
        "Total Drives": len(drives),
        "Total Applications": len(applications),
    }
    return {
        "chart_1": {"labels": list(applications_per_drive.keys()), "values": list(applications_per_drive.values())},
        "chart_2": {"labels": list(branch_counts.keys()), "values": list(branch_counts.values())},
        "chart_3": {"labels": list(batch_counts.keys()), "values": list(batch_counts.values())},
        "chart_4": _status_counts(applications),
        "Cards": cards,
    }


@celery.task(bind=True)
def admin_student_data(self):
    students = Student.query.all()
    batches = {student.batch for student in students}
    cards = {
        "Total Students": len(students),
        "Total Batches": len(batches),
        "Female Student": sum(1 for s in students if s.gender == "Female"),
        "Above 9 CGPA": sum(1 for s in students if s.cgpa >= 9),
    }
    return {"Students": [student.info() for student in students], "Cards": cards}


@celery.task(bind=True)
def admin_company_data(self):
    companies = Company.query.all()
    applications = Application.query.all()
    cards = {
        "Total Companies": len(companies),
        "Sectors": len({company.company_type for company in companies}),
        "Total Application": len(applications),
        "Accepted Student": sum(1 for a in applications if a.status == "accepted"),
    }
    return {"Companies": [company.info() for company in companies], "Cards": cards}


@celery.task(bind=True)
def admin_drive_data(self):
    drives = PlacementDrive.query.all()
    today = datetime.now().date()
    cards = {
        "Total Drives": len(drives),
        "Job Types": len({drive.job_type for drive in drives}),
        "Created Today": sum(1 for d in drives if d.created_date.date() == today),
        "Higher CGPA": sum(1 for d in drives if d.eligibility_cgpa >= 9.0),
    }
    drives_by_company = {
        company.company_name: [drive.info() for drive in company.drive]
        for company in Company.query.all()
    }
    return {"Drive": drives_by_company, "Cards": cards}


@celery.task(bind=True)
def admin_application_data(self):
    applications = Application.query.all()
    cards = {
        "Shortlisted Application": sum(1 for a in applications if a.status == "shortlist"),
        "Selected Application": sum(1 for a in applications if a.status == "accepted"),
        "Pending Application": sum(1 for a in applications if a.status == "pending"),
        "Rejected Application": sum(1 for a in applications if a.status == "reject"),
    }
    return {"Application": [application.info() for application in applications], "Cards": cards}


@celery.task(bind=True)
def company_placement_data(self, user_id):
    user = User.query.get(user_id)
    company = user.company_info if user else None
    if not company:
        return {"Drive": [], "Cards": {}}
    drives = company.drive
    today = datetime.now().date()
    cards = {
        "Total Drives": len(drives),
        "Job Types": len({drive.job_type for drive in drives}),
        "Created Today": sum(1 for drive in drives if drive.created_date.date() == today),
        "Higher CGPA": sum(1 for drive in drives if drive.eligibility_cgpa >= 9.0),
    }
    return {"Drive": [drive.info() for drive in drives], "Cards": cards}


@celery.task(bind=True)
def company_application_data(self, user_id):
    user = User.query.get(user_id)
    company = user.company_info if user else None
    if not company:
        return {"Application": [], "Cards": {}}

    grouped = []
    applications = []
    for drive in company.drive:
        drive_applications = [application.info() for application in drive.application]
        applications.extend(drive.application)
        grouped.append(
            {
                "name": drive.title,
                "applications": drive_applications,
            }
        )

    cards = {
        "Shortlisted Application": sum(1 for a in applications if a.status == "shortlist"),
        "Selected Application": sum(1 for a in applications if a.status == "accepted"),
        "Pending Application": sum(1 for a in applications if a.status == "pending"),
        "Rejected Application": sum(1 for a in applications if a.status == "reject"),
    }
    return {"Application": grouped, "Cards": cards}


@celery.task(bind=True)
def student_drive_data(self, user_id):
    user = User.query.get(user_id)
    student = user.student_info if user else None
    if not student:
        return {"Drive": [], "Cards": {}}

    applied_ids = {application.drive_id for application in student.application}
    today = datetime.now().date()
    drives = [
        drive
        for drive in PlacementDrive.query.filter_by(status="accepted").all()
        if drive.id not in applied_ids
        and drive.deadline.date() >= today
        and drive.eligibility_cgpa <= student.cgpa
    ]
    cards = {
        "Total Companies": Company.query.filter_by(is_verified=True, is_blocked=False).count(),
        "Total Drive": PlacementDrive.query.filter_by(status="accepted").count(),
        "Branch": student.branch or "-",
        "CGPA": student.cgpa,
    }
    return {"Drive": [drive.info() for drive in drives], "Cards": cards}


@celery.task(bind=True)
def student_application_data(self, user_id):
    user = User.query.get(user_id)
    student = user.student_info if user else None
    if not student:
        return {"Application": [], "Cards": {}}
    cards = {
        "Total Companies": Company.query.filter_by(is_verified=True, is_blocked=False).count(),
        "Total Drive": PlacementDrive.query.filter_by(status="accepted").count(),
        "Branch": student.branch or "-",
        "CGPA": student.cgpa,
    }
    return {
        "Application": [application.info() for application in student.application],
        "Cards": cards,
    }
