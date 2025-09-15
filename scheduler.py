from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

from Routers.trello_router import send_monthly_reminder

TIMEZONE: str = "Europe/Moscow"


def setup_scheduler(bot):
    """Настройка планировщика для автоматической проверки"""
    scheduler = AsyncIOScheduler(timezone=TIMEZONE)

    # Запуск проверки в первый понедельник каждого месяца в 10:00
    scheduler.add_job(
        send_monthly_reminder,
        CronTrigger(day_of_week='mon', week='1', hour=10, minute=0),
        args=[bot],
        id="monthly_reminder"
    )
    
    return scheduler
