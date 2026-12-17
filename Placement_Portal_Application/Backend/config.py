import os
from datetime import timedelta

from dotenv import load_dotenv

load_dotenv()


def _as_bool(value, default=False):
    if value is None:
        return default
    return str(value).strip().lower() in {"1", "true", "yes", "on"}


class config:
    """Application configuration loaded from environment variables."""

    DEBUG = _as_bool(os.environ.get("FLASK_DEBUG"), default=False)
    TESTING = False
    # Let Flask (not Flask-RESTful) render JWT/validation errors as JSON.
    PROPAGATE_EXCEPTIONS = True

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "SQLALCHEMY_DATABASE_URI", "sqlite:///db.sqlite3"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = _as_bool(
        os.environ.get("SQLALCHEMY_TRACK_MODIFICATIONS"), default=False
    )

    # Flask-Security
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")
    SECURITY_PASSWORD_SALT = os.environ.get(
        "SECURITY_PASSWORD_SALT", "dev-password-salt-change-me"
    )
    SECURITY_AUTHENTICATION_HEADER = os.environ.get(
        "SECURITY_AUTHENTICATION_HEADER", "Authorization"
    )
    SECURITY_AUTHENTICATION_METHOD = os.environ.get(
        "SECURITY_AUTHENTICATION_METHOD", "token"
    )

    # JWT
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "dev-jwt-secret-change-me")
    JWT_TOKEN_EXPIRES = timedelta(
        minutes=int(os.environ.get("JWT_TOKEN_EXPIRES", "60"))
    )

    # CORS: comma separated list of allowed origins
    CORS_ORIGINS = [
        origin.strip()
        for origin in os.environ.get(
            "CORS_ORIGINS",
            "http://localhost:5173,http://127.0.0.1:5173",
        ).split(",")
        if origin.strip()
    ]

    # Celery / Redis
    broker_url = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
    result_backend = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
    CELERY_WORKER_PING_TIMEOUT = float(
        os.environ.get("CELERY_WORKER_PING_TIMEOUT", "0.25")
    )

    # Mail
    MAIL_SERVER = os.environ.get("MAIL_SERVER", "smtp.gmail.com")
    MAIL_PORT = int(os.environ.get("MAIL_PORT", "587"))
    MAIL_USE_TLS = _as_bool(os.environ.get("MAIL_USE_TLS"), default=True)
    MAIL_USE_SSL = _as_bool(os.environ.get("MAIL_USE_SSL"), default=False)
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD")
    MAIL_DEFAULT_SENDER = os.environ.get("MAIL_DEFAULT_SENDER")
    # Keep email side effects disabled during local development unless explicitly enabled.
    MAIL_SUPPRESS_SEND = _as_bool(
        os.environ.get("MAIL_SUPPRESS_SEND"), default=True
    )

    # Bootstrap admin account
    ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL", "admin@portal.local")
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "Admin@12345")
    ADMIN_NAME = os.environ.get("ADMIN_NAME", "Portal Admin")
