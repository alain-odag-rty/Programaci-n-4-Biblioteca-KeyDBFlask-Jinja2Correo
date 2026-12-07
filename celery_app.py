
import os

from celery import Celery
from dotenv import load_dotenv

load_dotenv()

celery = Celery(
    "biblioteca",
    broker=os.getenv(
        "CELERY_BROKER_URL",
        "redis://localhost:6379/0"
    ),
    include=["tasks"]
)

celery.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="America/Panama",
    enable_utc=True
)