import csv
import io
from datetime import date, datetime

from flask import Blueprint, request, send_file
from flask_jwt_extended import (
    create_access_token,
    get_jwt,
    get_jwt_identity,
    jwt_required,
)
from flask_restful import Api, Resource
from flask_security.utils import verify_password

from helper import (
    check_credential,
    check_role,
    create_company,
    create_student,
    export_rows,
    is_token_revoked,
    parse_date,
    revoke_token,
    validate_company_payload,
    validate_email,
    validate_password,
    validate_student_payload,
)
from model import (
    APPLICATION_STATUSES,
    Application,
    Company,
    PlacementDrive,
    Student,
    User,
    db,
)
from task import (
    admin_application_data,
    admin_company_data,
    admin_dashboard_data,
    admin_drive_data,
    admin_student_data,
    company_application_data,
    company_dashboard_data,
    company_drive_accepted,
    company_drive_rejected,
    company_placement_data,
    company_verified,
    dispatch_email,
    run_read_task,
    student_application_data,
    student_dashboard_data,
    student_drive_data,
    student_rejected,
    student_selected,
    student_shortlisted,
)

auth = Blueprint("auth", __name__)
auth_api = Api(auth)

admin = Blueprint("admin", __name__)
admin_api = Api(admin)

student = Blueprint("student", __name__)
student_api = Api(student)

company = Blueprint("company", __name__)
company_api = Api(company)


# ---------------------------------------------------------------------------
# Small response helpers
# ---------------------------------------------------------------------------


def _error(message, status=200):
    return {"status_code": 1, "message": message}, status


def _json():
    return request.get_json(silent=True) or {}


def _as_int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _csv_response(rows, filename):
    text = io.StringIO()
    if rows:
        writer = csv.DictWriter(text, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    else:
        text.write("No data available\n")
    payload = io.BytesIO(text.getvalue().encode("utf-8-sig"))
    return send_file(
        payload,
        mimetype="text/csv",
        as_attachment=True,
        download_name=filename,
    )


def _current_user():
    identity = _as_int(get_jwt_identity())
    return User.query.get(identity) if identity else None


# ---------------------------------------------------------------------------
# Authentication
# ---------------------------------------------------------------------------


class Login(Resource):
    def post(self):
        data = _json()
        check = check_credential(data, ["email", "password"])
        if check["status_code"] != 0:
            return _error(check["message"])

        email = str(data["email"]).strip().lower()
        user = User.query.filter_by(email=email).first()
        if not user or not verify_password(str(data["password"]), user.password):
            return _error("Invalid email or password")

        if not user.active:
            return _error("This account has been disabled")

        if user.company_info:
            company_info = user.company_info
            if company_info.is_blocked:
                return _error("Your company account has been blocked by the admin")
            if not company_info.is_verified:
                return _error("Your company is awaiting verification")
            name = company_info.company_name
            role_name = "Company"
        elif user.student_info:
            student_info = user.student_info
            if student_info.is_blocked:
                return _error("Your student account has been blocked by the admin")
            name = student_info.user_name
            role_name = "Student"
        elif user.primary_role() == "Admin":
            name = "Admin"
            role_name = "Admin"
        else:
            return _error("This account is not linked to a profile")

        token = create_access_token(
            identity=str(user.id), additional_claims={"role": role_name}
        )
        return {
            "status_code": 0,
            "token": token,
            "User": {"id": user.id, "name": name, "role": role_name},
        }


class Register(Resource):
    def post(self):
        data = _json()
        check = check_credential(data, ["email", "password", "role"])
        if check["status_code"] != 0:
            return _error(check["message"])

        role_name = str(data.get("role", "")).strip()
        if role_name not in ("Student", "Company"):
            return _error("Role must be Student or Company")

        if not validate_email(data["email"]):
            return _error("Enter a valid email address")
        if not validate_password(data["password"]):
            return _error("Password must be at least 6 characters")

        if role_name == "Student":
            required = [
                "user_name",
                "name",
                "gender",
                "state",
                "pin",
                "roll_number",
                "cgpa",
                "city",
                "experience",
                "age",
                "batch",
            ]
            check = check_credential(
                data, required + ["github_link", "linkdln_link"], optional=["github_link", "linkdln_link"]
            )
            if check["status_code"] != 0:
                return _error(check["message"])
            validation = validate_student_payload(data)
            if validation["status_code"] != 0:
                return _error(validation["message"])
            try:
                result = create_student(data)
            except Exception:
                db.session.rollback()
                return _error("Could not create the student account. Please try again.")
        else:
            required = [
                "company_name",
                "company_type",
                "company_description",
                "company_location",
                "company_hr",
                "company_hr_contact",
            ]
            check = check_credential(
                data, required + ["company_website"], optional=["company_website"]
            )
            if check["status_code"] != 0:
                return _error(check["message"])
            validation = validate_company_payload(data)
            if validation["status_code"] != 0:
                return _error(validation["message"])
            try:
                result = create_company(data)
            except Exception:
                db.session.rollback()
                return _error("Could not create the company account. Please try again.")

        return {"status_code": result["status_code"], "message": result["message"]}


# ---------------------------------------------------------------------------
# Admin
# ---------------------------------------------------------------------------


class Admin(Resource):
    READ_TASKS = {
        "student": (admin_student_data, ()),
        "company": (admin_company_data, ()),
        "drives": (admin_drive_data, ()),
        "drive": (admin_drive_data, ()),
        "application": (admin_application_data, ()),
        "applications": (admin_application_data, ()),
        "dashboard": (admin_dashboard_data, ()),
    }

    @jwt_required()
    def get(self, info):
        permission = check_role("Admin", "", get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)

        entry = self.READ_TASKS.get(str(info).lower())
        if not entry:
            return _error("Unknown admin resource", 404)
        task, args = entry
        return run_read_task(task, *args)

    @jwt_required()
    def patch(self, role_key, id):
        permission = check_role("Admin", "", get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)

        if str(role_key).lower() == "student":
            record = Student.query.get(id)
            label = "Student"
        elif str(role_key).lower() == "company":
            record = Company.query.get(id)
            label = "Company"
        else:
            return _error("You can only block students or companies", 400)

        if not record:
            return _error(f"{label} not found", 404)

        record.is_blocked = not record.is_blocked
        db.session.commit()
        state = "blocked" if record.is_blocked else "unblocked"
        return {
            "status_code": 0,
            "message": f"{label} {state} successfully",
            "blocked": record.is_blocked,
        }


class AdminCheck(Resource):
    @jwt_required()
    def get(self):
        permission = check_role("Admin", "", get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)

        role_key = str(request.args.get("role", "")).lower()
        key = str(request.args.get("key", "")).strip()
        if not key:
            return _error("Search value is required")

        key_id = _as_int(key)
        record = None
        if role_key == "student":
            record = (
                Student.query.get(key_id)
                if key_id is not None
                else Student.query.filter_by(user_name=key).first()
            )
        elif role_key == "company":
            record = (
                Company.query.get(key_id)
                if key_id is not None
                else Company.query.filter_by(company_name=key).first()
            )
        elif role_key == "drive":
            record = PlacementDrive.query.get(key_id) if key_id is not None else None
        elif role_key == "application":
            record = Application.query.get(key_id) if key_id is not None else None
        else:
            return _error("Unknown search category", 400)

        if not record:
            return _error("No matching record found")
        return {"status_code": 0, "data": record.info()}

    @jwt_required()
    def patch(self, id):
        permission = check_role("Admin", "", get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)

        company_record = Company.query.get(id)
        if not company_record:
            return _error("Company not found", 404)

        company_record.is_verified = True
        db.session.commit()
        dispatch_email(company_verified, company_record.credentials.id)
        return {"status_code": 0, "message": "Company verified successfully"}


class AdminDrive(Resource):
    @jwt_required()
    def patch(self, key, id):
        permission = check_role("Admin", "", get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)

        action = str(key).lower()

        if action == "company":
            company_record = Company.query.get(id)
            if not company_record:
                return _error("Company not found", 404)
            company_record.is_verified = True
            db.session.commit()
            dispatch_email(company_verified, company_record.credentials.id)
            return {"status_code": 0, "message": "Company verified successfully"}

        drive = PlacementDrive.query.get(id)
        if not drive:
            return _error("Placement drive not found", 404)

        if action in ("verify_drive", "approve_drive", "accepted"):
            drive.status = "accepted"
            message = "Drive approved successfully"
            dispatch_email(
                company_drive_accepted,
                drive.company_info.credentials.id,
                drive.title,
            )
        elif action in ("reject_drive", "rejected", "reject"):
            drive.status = "rejected"
            message = "Drive rejected"
            dispatch_email(
                company_drive_rejected,
                drive.company_info.credentials.id,
                drive.title,
            )
        else:
            return _error("Unknown drive action", 400)

        db.session.commit()
        return {"status_code": 0, "message": message, "status": drive.status}


class AdminDownload(Resource):
    @jwt_required()
    def get(self):
        permission = check_role("Admin", "", get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)

        role_key = str(request.args.get("role", "")).strip()
        allowed = {"Student": "Student", "Company": "Company", "Drive": "Drive", "Application": "Application"}
        if role_key not in allowed:
            return _error("Download type must be Student, Company, Drive or Application", 400)

        rows = export_rows(role_key)
        filename = f"{role_key.upper()}_REPORT.csv"
        return _csv_response(rows, filename)


# ---------------------------------------------------------------------------
# Company
# ---------------------------------------------------------------------------


class CompanyAPI(Resource):
    READ_TASKS = {
        "placement": (company_placement_data, True),
        "drive": (company_placement_data, True),
        "application": (company_application_data, True),
        "dashboard": (company_dashboard_data, True),
    }

    @jwt_required()
    def get(self, user_id, key):
        permission = check_role("Company", user_id, get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)

        entry = self.READ_TASKS.get(str(key).lower())
        if not entry:
            return _error("Unknown company resource", 404)
        task, needs_user = entry
        return run_read_task(task, user_id) if needs_user else run_read_task(task)

    @jwt_required()
    def post(self):
        claims = get_jwt()
        if claims.get("role") != "Company":
            return _error("Only companies can create placement drives", 403)

        user = _current_user()
        if not user or not user.company_info:
            return _error("Company profile not found", 404)
        if user.company_info.is_blocked:
            return _error("Your company account is blocked", 403)

        data = _json()
        required = [
            "Title",
            "Description",
            "Salary",
            "Location",
            "Job_Type",
            "Eligibility_CGPA",
            "Skill_Required",
            "Deadline",
        ]
        check = check_credential(data, required)
        if check["status_code"] != 0:
            return _error(check["message"])

        deadline = parse_date(data.get("Deadline"))
        if not deadline:
            return _error("Deadline must be a valid date (YYYY-MM-DD)")
        if deadline.date() < date.today():
            return _error("Deadline cannot be in the past")

        try:
            salary = float(data["Salary"])
            eligibility = float(data["Eligibility_CGPA"])
        except (TypeError, ValueError):
            return _error("Salary and eligibility CGPA must be numbers")
        if salary < 0 or not 0 <= eligibility <= 10:
            return _error("Check the salary and eligibility CGPA values")

        title = str(data["Title"]).strip()
        existing = PlacementDrive.query.filter_by(
            company_id=user.company_info.id, title=title
        ).first()
        if existing:
            return _error("You already have a drive with this title")

        drive = PlacementDrive(
            title=title,
            description=str(data["Description"]).strip(),
            salary=salary,
            location=str(data["Location"]).strip(),
            job_type=str(data["Job_Type"]).strip(),
            eligibility_cgpa=eligibility,
            skill_required=str(data["Skill_Required"]).strip(),
            deadline=deadline,
            company_id=user.company_info.id,
            status="pending",
        )
        db.session.add(drive)
        db.session.commit()
        return {
            "status_code": 0,
            "user_id": user.id,
            "message": "Placement drive submitted for admin approval",
            "drive": drive.info(),
        }


class CompanyDownload(Resource):
    @jwt_required()
    def get(self):
        claims = get_jwt()
        user_id = request.args.get("user_id")
        if claims.get("role") == "Company":
            user_id = get_jwt_identity()
        elif claims.get("role") != "Admin":
            return _error("You do not have permission to export this data", 403)

        user = User.query.get(_as_int(user_id)) if user_id else None
        if not user or not user.company_info:
            return _error("Company not found", 404)

        key = str(request.args.get("key", "Drive")).strip()
        if key not in ("Drive", "Application"):
            return _error("Export type must be Drive or Application", 400)

        rows = export_rows(key, company_id=user.company_info.id)
        return _csv_response(rows, f"COMPANY_{key.upper()}.csv")

    @jwt_required()
    def patch(self, key, application_id):
        claims = get_jwt()
        if claims.get("role") != "Company":
            return _error("Only companies can update applications", 403)

        application = Application.query.get(application_id)
        if not application:
            return _error("Application not found", 404)

        user = _current_user()
        if (
            not user
            or not user.company_info
            or application.drive.company_id != user.company_info.id
        ):
            return _error("This application does not belong to your company", 403)

        action = str(key).lower()
        if action in ("reject", "rejected"):
            status = "reject"
        elif action in ("shortlist", "shortlisted"):
            status = "shortlist"
        elif action in ("accept", "accepted", "select", "selected"):
            status = "accepted"
        else:
            return _error("Action must be shortlist, accept or reject", 400)

        if application.status not in APPLICATION_STATUSES:
            return _error("Application has an invalid status", 400)

        application.status = status
        db.session.commit()

        company_name = application.drive.company_info.company_name
        student_user_id = (
            application.student_info.credentials.id
            if application.student_info.credentials
            else None
        )
        if student_user_id:
            if status == "shortlist":
                dispatch_email(student_shortlisted, student_user_id, company_name)
            elif status == "accepted":
                dispatch_email(student_selected, student_user_id, company_name)
            else:
                dispatch_email(student_rejected, student_user_id, company_name)

        return {
            "status_code": 0,
            "message": f"Application marked as {status}",
            "student_id": student_user_id,
            "status": status,
        }


class CompanySearch(Resource):
    @jwt_required()
    def get(self):
        user_id = request.args.get("user_id")
        permission = check_role("Company", user_id, get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)

        user = User.query.get(_as_int(user_id))
        if not user or not user.company_info:
            return _error("Company not found", 404)

        search_key = str(request.args.get("search_key", "")).lower()
        key = str(request.args.get("key", "")).strip()
        key_id = _as_int(key)
        if not key:
            return _error("Search value is required")

        if search_key == "drive":
            query = PlacementDrive.query.filter_by(company_id=user.company_info.id)
            drive = query.get(key_id) if key_id is not None else query.filter(
                PlacementDrive.title.ilike(f"%{key}%")
            ).first()
            if not drive:
                return _error("No matching drive found")
            return {"status_code": 0, "data": drive.info()}

        if search_key == "application":
            application = Application.query.get(key_id) if key_id is not None else None
            if (
                not application
                or application.drive.company_id != user.company_info.id
            ):
                return _error("No matching application found")
            return {"status_code": 0, "data": application.info()}

        return _error("Search type must be Drive or Application", 400)


class CompanyProfile(Resource):
    @jwt_required()
    def get(self, user_id):
        permission = check_role("Company", user_id, get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)
        user = User.query.get(user_id)
        if not user or not user.company_info:
            return _error("Company not found", 404)
        return {"status_code": 0, "data": user.company_info.profile()}


# ---------------------------------------------------------------------------
# Student
# ---------------------------------------------------------------------------


class StudentAPI(Resource):
    READ_TASKS = {
        "drive": student_drive_data,
        "application": student_application_data,
        "dashboard": student_dashboard_data,
    }

    @jwt_required()
    def get(self, user_id, key):
        permission = check_role("Student", user_id, get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)

        task = self.READ_TASKS.get(str(key).lower())
        if not task:
            return _error("Unknown student resource", 404)
        return run_read_task(task, user_id)

    @jwt_required()
    def post(self, user_id, drive_id):
        permission = check_role("Student", user_id, get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)

        user = User.query.get(user_id)
        if not user or not user.student_info:
            return _error("Student not found", 404)
        student_info = user.student_info
        if student_info.is_blocked:
            return _error("Your account is blocked. Please contact the admin.", 403)

        drive = PlacementDrive.query.get(drive_id)
        if not drive:
            return _error("Placement drive not found", 404)
        if drive.status != "accepted":
            return _error("This drive is not open for applications")
        if drive.deadline.date() < date.today():
            return _error("The application deadline has passed")
        if student_info.cgpa < drive.eligibility_cgpa:
            return _error(
                f"This drive requires a minimum CGPA of {drive.eligibility_cgpa:g}"
            )
        if Application.query.filter_by(
            student_id=student_info.id, drive_id=drive.id
        ).first():
            return _error("You have already applied to this drive")

        application = Application(student_id=student_info.id, drive_id=drive.id)
        db.session.add(application)
        db.session.commit()
        return {
            "status_code": 0,
            "message": "Application submitted successfully",
            "application_id": application.id,
        }


class StudentDownload(Resource):
    @jwt_required()
    def get(self, user_id):
        permission = check_role("Student", user_id, get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)
        rows = export_rows("Application", user_id=user_id)
        return _csv_response(rows, "MY_APPLICATIONS.csv")


class StudentProfile(Resource):
    @jwt_required()
    def get(self, user_id):
        permission = check_role("Student", user_id, get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)
        user = User.query.get(user_id)
        if not user or not user.student_info:
            return _error("Student not found", 404)
        return {"status_code": 0, "data": user.student_info.profile()}


class StudentSearch(Resource):
    @jwt_required()
    def get(self, user_id, id):
        permission = check_role("Student", user_id, get_jwt())
        if permission["status_code"] != 0:
            return _error(permission["message"], 403)
        user = User.query.get(user_id)
        if not user or not user.student_info:
            return _error("Student not found", 404)

        for application in user.student_info.application:
            if str(application.id) == str(id):
                return {"status_code": 0, "data": application.info()}
        return _error("No matching application found")


# ---------------------------------------------------------------------------
# Logout
# ---------------------------------------------------------------------------


class Logout(Resource):
    @jwt_required()
    def get(self, user_id):
        identity = get_jwt_identity()
        if str(identity) != str(user_id):
            return _error("You can only log out of your own account", 403)

        claims = get_jwt()
        revoked = revoke_token(claims.get("jti"), claims.get("exp", 0))
        return {
            "status_code": 0,
            "message": "Logged out successfully",
            "token_revoked": revoked,
        }


# ---------------------------------------------------------------------------
# Route registration
# ---------------------------------------------------------------------------

auth_api.add_resource(Login, "/login")
auth_api.add_resource(Register, "/register")

admin_api.add_resource(Admin, "/admin/<string:info>", "/admin/<string:role_key>/<int:id>")
admin_api.add_resource(AdminCheck, "/admin/search", "/admin/verify/<int:id>")
admin_api.add_resource(AdminDownload, "/admin/download")
admin_api.add_resource(AdminDrive, "/admin-verify/<string:key>/<int:id>")
admin_api.add_resource(Logout, "/admin/logout/<int:user_id>")

company_api.add_resource(
    CompanyAPI, "/company", "/company/<int:user_id>/<string:key>"
)
company_api.add_resource(
    CompanyDownload,
    "/company/download",
    "/company/update_status/<string:key>/<int:application_id>",
)
company_api.add_resource(CompanySearch, "/company/search")
company_api.add_resource(CompanyProfile, "/company/profile/<int:user_id>")
company_api.add_resource(Logout, "/company/logout/<int:user_id>")

student_api.add_resource(
    StudentAPI, "/student/<string:key>/<int:user_id>", "/student/<int:user_id>/<int:drive_id>"
)
student_api.add_resource(StudentProfile, "/student/profile/<int:user_id>")
student_api.add_resource(StudentDownload, "/student/download/<int:user_id>")
student_api.add_resource(StudentSearch, "/student/search/<int:user_id>/<int:id>")
student_api.add_resource(Logout, "/student/logout/<int:user_id>")
