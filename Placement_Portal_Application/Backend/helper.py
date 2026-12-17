import os
import re
from datetime import datetime

from flask_security.utils import hash_password

from model import (
    Application,
    Company,
    PlacementDrive,
    Role,
    Student,
    User,
    db,
    user_datastore,
)

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PHONE_RE = re.compile(r"^[0-9]{7,15}$")
PIN_RE = re.compile(r"^[0-9]{4,10}$")

# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------


def check_credential(data: dict, keys: list, optional: list | None = None):
    """Validate that required keys exist and are not empty.

    ``optional`` keys may be missing or blank without failing validation.
    """
    optional = set(optional or [])

    if not isinstance(data, dict) or not data:
        return {"status_code": 1, "message": "Request body is required"}

    missing = [key for key in keys if key not in data]
    if missing:
        return {
            "status_code": 1,
            "message": f"Missing field(s): {', '.join(sorted(missing))}",
        }

    empty = [
        key
        for key in keys
        if key not in optional and str(data.get(key, "")).strip() == ""
    ]
    if empty:
        return {
            "status_code": 1,
            "message": f"Please fill in: {', '.join(sorted(empty))}",
        }

    return {"status_code": 0, "data": data}


def validate_email(value: str) -> bool:
    return bool(EMAIL_RE.match(str(value or "").strip()))


def validate_password(value: str) -> bool:
    return len(str(value or "")) >= 6


def validate_student_payload(data: dict):
    errors = []
    if not validate_email(data.get("email")):
        errors.append("Enter a valid email address")
    if not validate_password(data.get("password")):
        errors.append("Password must be at least 6 characters")

    try:
        age = int(data.get("age"))
    except (TypeError, ValueError):
        age = 0
    if not 15 <= age <= 70:
        errors.append("Age must be between 15 and 70")

    try:
        cgpa = float(data.get("cgpa"))
    except (TypeError, ValueError):
        cgpa = -1
    if not 0 <= cgpa <= 10:
        errors.append("CGPA must be between 0 and 10")

    try:
        experience = int(data.get("experience", 0))
    except (TypeError, ValueError):
        experience = -1
    if experience < 0:
        errors.append("Experience cannot be negative")

    contact = str(data.get("contact", "")).strip()
    if not PHONE_RE.match(contact):
        errors.append("Contact number must contain 7 to 15 digits")

    pin = str(data.get("pin", "")).strip()
    if not PIN_RE.match(pin):
        errors.append("PIN must contain 4 to 10 digits")

    gender = str(data.get("gender", "")).strip().capitalize()
    if gender not in {"Male", "Female", "Other"}:
        errors.append("Gender must be Male, Female or Other")

    if not str(data.get("roll_number", "")).strip():
        errors.append("Roll number is required")

    if errors:
        return {"status_code": 1, "message": "; ".join(errors)}
    return {"status_code": 0, "data": data}


def validate_company_payload(data: dict):
    errors = []
    if not validate_email(data.get("email")):
        errors.append("Enter a valid email address")
    if not validate_password(data.get("password")):
        errors.append("Password must be at least 6 characters")

    contact = str(data.get("company_hr_contact", "")).strip()
    if not PHONE_RE.match(contact):
        errors.append("HR contact must contain 7 to 15 digits")

    if errors:
        return {"status_code": 1, "message": "; ".join(errors)}
    return {"status_code": 0, "data": data}


def parse_date(value):
    if isinstance(value, datetime):
        return value
    try:
        return datetime.strptime(str(value).strip(), "%Y-%m-%d")
    except (TypeError, ValueError):
        return None


# ---------------------------------------------------------------------------
# Account creation
# ---------------------------------------------------------------------------


def check_unique(name, email, contact, role):
    if User.query.filter_by(email=str(email).strip().lower()).first():
        return {"status_code": 1, "message": "Email is already registered"}

    role_name = "Student" if role == "Student" else "Company"
    if role_name == "Student":
        if Student.query.filter_by(user_name=name).first():
            return {"status_code": 1, "message": "Username is already registered"}
        if Student.query.filter_by(contact=str(contact)).first():
            return {"status_code": 1, "message": "Contact is already registered"}
    else:
        if Company.query.filter_by(company_name=name).first():
            return {"status_code": 1, "message": "Company name is already registered"}
        if Company.query.filter_by(company_hr_contact=str(contact)).first():
            return {"status_code": 1, "message": "Contact is already registered"}
    return {"status_code": 0, "message": "All credentials are valid"}


def create_user(data: dict, role: str):
    message = check_unique(
        data.get("user_name") or data.get("company_name"),
        data.get("email"),
        data.get("contact") or data.get("company_hr_contact"),
        data.get("role", role),
    )
    if message["status_code"] != 0:
        return message

    role_record = Role.query.filter_by(name=role).first()
    if not role_record:
        return {"status_code": 1, "message": f"Role {role} is not configured"}

    new_user = user_datastore.create_user(
        email=str(data["email"]).strip().lower(),
        password=hash_password(data["password"]),
        roles=[role_record],
        active=True,
    )
    return {"status_code": 0, "user": new_user}


def create_student(data: dict):
    validation = validate_student_payload(data)
    if validation["status_code"] != 0:
        return validation

    new_user = create_user(data, "Student")
    if new_user["status_code"] != 0:
        return new_user

    new_student = Student(
        user_name=str(data["user_name"]).strip(),
        name=str(data["name"]).strip(),
        gender=str(data["gender"]).strip().capitalize(),
        state=str(data["state"]).strip(),
        experience=int(data.get("experience", 0)),
        city=str(data["city"]).strip(),
        pin=str(data["pin"]).strip(),
        roll_number=str(data["roll_number"]).strip(),
        cgpa=float(data["cgpa"]),
        github_link=str(data.get("github_link") or "").strip(),
        linkdln_link=str(data.get("linkdln_link") or "").strip(),
        age=int(data["age"]),
        branch=str(data.get("branch") or "").strip(),
        batch=str(data["batch"]).strip(),
        contact=str(data["contact"]).strip(),
        credentials=new_user["user"],
    )
    db.session.add(new_student)
    db.session.commit()
    return {"status_code": 0, "message": "Student account created successfully"}


def create_company(data: dict):
    validation = validate_company_payload(data)
    if validation["status_code"] != 0:
        return validation

    new_user = create_user(data, "Company")
    if new_user["status_code"] != 0:
        return new_user

    new_company = Company(
        company_name=str(data["company_name"]).strip(),
        company_type=str(data["company_type"]).strip(),
        company_description=str(data["company_description"]).strip(),
        company_location=str(data["company_location"]).strip(),
        company_website=str(data.get("company_website") or "").strip(),
        company_hr=str(data["company_hr"]).strip(),
        company_hr_contact=str(data["company_hr_contact"]).strip(),
        credentials=new_user["user"],
    )
    db.session.add(new_company)
    db.session.commit()
    return {
        "status_code": 0,
        "message": "Company account created. An admin will verify it shortly.",
    }


# ---------------------------------------------------------------------------
# Serialisation helpers
# ---------------------------------------------------------------------------


def get_info(sql_object, role):
    if role == "Student":
        return [item.info() for item in sql_object]
    if role == "Company":
        return [item.info() for item in sql_object]
    if role == "Placement":
        return [item.info() for item in sql_object]
    return [item.info() for item in sql_object]


def export_rows(kind, company_id=None, user_id=None):
    """Return a list of dictionaries for CSV export."""
    if kind == "Student":
        return [student.download() for student in Student.query.order_by(Student.id)]
    if kind == "Company":
        return [company.download() for company in Company.query.order_by(Company.id)]
    if kind == "Drive":
        if company_id is not None:
            drives = PlacementDrive.query.filter_by(company_id=company_id)
        else:
            drives = PlacementDrive.query
        return [drive.download() for drive in drives.order_by(PlacementDrive.id)]
    if kind == "Application":
        if company_id is not None:
            rows = []
            for drive in PlacementDrive.query.filter_by(company_id=company_id):
                rows.extend(application.info() for application in drive.application)
            return rows
        if user_id is not None:
            user = User.query.get(user_id)
            if not user or not user.student_info:
                return []
            return [
                application.info()
                for application in user.student_info.application
            ]
        return [
            application.info()
            for application in Application.query.order_by(Application.id)
        ]
    return []


# ---------------------------------------------------------------------------
# Authorisation
# ---------------------------------------------------------------------------


def check_role(required, user_id, claims):
    required = required if isinstance(required, (list, tuple, set)) else [required]
    current_role = (claims or {}).get("role")
    if current_role not in required:
        return {
            "status_code": 1,
            "message": "You do not have permission to perform this action",
        }
    if current_role != "Admin" and str(user_id) != str((claims or {}).get("sub")):
        return {
            "status_code": 1,
            "message": "You cannot access another user's data",
        }
    return {"status_code": 0}


# Backwards-compatible alias used by older modules.
role = check_role


# ---------------------------------------------------------------------------
# JWT blocklist backed by Redis (gracefully degrades if Redis is unavailable)
# ---------------------------------------------------------------------------

_redis_client = None


def _redis():
    global _redis_client
    if _redis_client is not None:
        return _redis_client
    try:
        import redis

        _redis_client = redis.from_url(
            os.environ.get("REDIS_URL", "redis://localhost:6379/0"),
            decode_responses=True,
            socket_connect_timeout=1,
            socket_timeout=1,
        )
        _redis_client.ping()
    except Exception:
        _redis_client = False
    return _redis_client


def revoke_token(jti, exp):
    client = _redis()
    if not client or not jti:
        return False
    ttl = max(int(exp) - int(datetime.utcnow().timestamp()), 1)
    try:
        client.setex(f"revoked:{jti}", ttl, "1")
        return True
    except Exception:
        return False


def is_token_revoked(jti):
    client = _redis()
    if not client or not jti:
        return False
    try:
        return bool(client.exists(f"revoked:{jti}"))
    except Exception:
        return False
