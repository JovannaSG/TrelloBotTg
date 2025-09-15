import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import config
from Routers import main_routers
from Routers.trello_router import router as trello_router
from scheduler import setup_scheduler

# We turn on logging so as not to miss important messages
logging.basicConfig(level=logging.INFO)
bot = Bot(
    token=config.bot_token.get_secret_value(),
    default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN)
)
dp = Dispatcher()


# start polling and new updates
async def main() -> None:
    scheduler = setup_scheduler(bot)
    scheduler.start()

    await bot.delete_webhook(drop_pending_updates=True)
    dp.include_routers(
        main_routers.router,
        trello_router
    )
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
