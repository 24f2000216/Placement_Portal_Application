import os

from celery import Celery
from celery.schedules import crontab

celery = Celery("placement_portal")


def make_celery(app):
    """Attach Flask configuration and app context to the Celery instance."""
    celery.conf.update(
        broker_url=app.config.get("broker_url", os.environ.get("REDIS_URL")),
        result_backend=app.config.get("result_backend", os.environ.get("REDIS_URL")),
        task_ignore_result=False,
        task_track_started=True,
        timezone="UTC",
        beat_schedule={
            "weekly-admin-report": {
                "task": "task.admin_weekly_report",
                "schedule": crontab(day_of_week="monday", hour=8, minute=0),
            },
            "weekly-student-report": {
                "task": "task.student_weekly_report",
                "schedule": crontab(day_of_week="monday", hour=8, minute=15),
            },
            "weekly-company-report": {
                "task": "task.company_weekly_report",
                "schedule": crontab(day_of_week="monday", hour=8, minute=30),
            },
        },
    )

    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask
    return celery
