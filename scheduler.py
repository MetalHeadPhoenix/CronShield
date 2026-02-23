import yaml
from apscheduler.schedulers.background import BackgroundScheduler


def get_jobs():
    jobs = scheduler.get_jobs()
    return jobs


scheduler = BackgroundScheduler(
    executors={
        "default": {"type": "threadpool", "max_workers": 5}
    },
    job_defaults={
        "coalesce": False,
        "max_instances": 2
    },
    timezone="Asia/Tehran"
)
try:
    with open("config.yaml", encoding="utf-8") as f:
        config = yaml.safe_load(f) or {}
except FileNotFoundError:
    config = {}

for job in config.get("jobs", []):
    scheduler.add_job(**job)

scheduler.start()
