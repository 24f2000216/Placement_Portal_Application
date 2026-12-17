import logging

from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_security import Security
from werkzeug.exceptions import HTTPException

from celery_setup import make_celery
from config import config
from extension import mail
from helper import is_token_revoked
from model import Role, User, db, user_datastore

jwt = JWTManager()

ROLE_DESCRIPTIONS = {
    "Admin": "The super user of the application with full access.",
    "Student": "A student of the institute who can apply for placement drives.",
    "Company": "A recruiting company that can publish placement drives.",
}


def _register_roles():
    for name, description in ROLE_DESCRIPTIONS.items():
        user_datastore.find_or_create_role(name=name, description=description)
    db.session.commit()


def _bootstrap_admin(app):
    """Create the default admin account if it does not exist yet."""
    from flask_security.utils import hash_password

    email = app.config["ADMIN_EMAIL"].strip().lower()
    if user_datastore.find_user(email=email):
        return

    user_datastore.create_user(
        email=email,
        password=hash_password(app.config["ADMIN_PASSWORD"]),
        roles=[user_datastore.find_role("Admin")],
        active=True,
    )
    db.session.commit()
    app.logger.info("Bootstrapped admin account: %s", email)


def _register_error_handlers(app):
    @app.errorhandler(HTTPException)
    def handle_http_exception(error):
        return (
            jsonify(
                {
                    "status_code": 1,
                    "message": error.description,
                    "code": error.code,
                }
            ),
            error.code,
        )

    @app.errorhandler(Exception)
    def handle_unexpected_exception(error):
        app.logger.exception("Unhandled error: %s", error)
        db.session.rollback()
        return (
            jsonify(
                {
                    "status_code": 1,
                    "message": "Something went wrong. Please try again.",
                }
            ),
            500,
        )


def created_app():
    app = Flask(__name__)
    app.config.from_object(config)

    CORS(
        app,
        resources={r"/*": {"origins": app.config.get("CORS_ORIGINS", "*")}},
        supports_credentials=True,
    )

    db.init_app(app)
    mail.init_app(app)
    jwt.init_app(app)
    Security(app, user_datastore, register_blueprint=False)

    from controller import admin, auth, company, student

    app.register_blueprint(auth)
    app.register_blueprint(admin)
    app.register_blueprint(company)
    app.register_blueprint(student)

    @app.get("/api/health")
    def health():
        from task import celery_worker_available

        return {
            "status": "ok",
            "database": "ok",
            "celery_worker": celery_worker_available(),
        }

    @jwt.token_in_blocklist_loader
    def check_revoked(jwt_header, jwt_payload):
        return is_token_revoked(jwt_payload.get("jti"))

    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return (
            jsonify({"status_code": 1, "message": "Your session has expired"}),
            401,
        )

    @jwt.invalid_token_loader
    def invalid_token_callback(reason):
        return (
            jsonify({"status_code": 1, "message": "Invalid authentication token"}),
            401,
        )

    @jwt.unauthorized_loader
    def missing_token_callback(reason):
        return (
            jsonify(
                {"status_code": 1, "message": "Authentication is required"}
            ),
            401,
        )

    @jwt.revoked_token_loader
    def revoked_token_callback(jwt_header, jwt_payload):
        return (
            jsonify({"status_code": 1, "message": "This session has been logged out"}),
            401,
        )

    _register_error_handlers(app)

    with app.app_context():
        db.create_all()
        _register_roles()
        _bootstrap_admin(app)

    return app


app = created_app()
celery = make_celery(app)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    app.run(host="0.0.0.0", port=5000, debug=app.config["DEBUG"])
