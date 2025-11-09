"""Worker entry point.

This is a basic example using Celery. You can also use RQ, Arq, or other task queues.
"""
from celery import Celery

from core.settings import get_settings

settings = get_settings()

# Initialize Celery
celery_app = Celery(
    "contract_ai_worker",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=["core.tasks.send_welcome_email"]
)

# Configure Celery
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30 minutes
    task_soft_time_limit=25 * 60,  # 25 minutes
)


if __name__ == "__main__":
    celery_app.start()


