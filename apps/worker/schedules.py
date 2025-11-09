"""Periodic task schedules (cron-like).

Configure scheduled tasks here.
"""
from celery.schedules import crontab

# Example: run every day at midnight
CELERY_BEAT_SCHEDULE = {
    "example-daily-task": {
        "task": "core.tasks.send_welcome_email.send_welcome_email",
        "schedule": crontab(hour=0, minute=0),
        "args": (),
    },
}


