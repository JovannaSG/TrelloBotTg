import logging
import requests

from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.filters import Command

from config import config
from Services.trello_service import trello_service
from Keyboards.main_menu_keyboard import (
    get_main_reply_keyboard,
    get_inline_tasks_keyboard,
    get_settings_keyboard
)

logger = logging.getLogger(__name__)
router = Router()

TRELLO_API_KEY = config.trello_api_key.get_secret_value()
TRELLO_TOKEN = config.trello_token.get_secret_value()
BOARD_ID = config.trello_board_id.get_secret_value()

CHAT_ID: str = config.chat_id.get_secret_value()


async def send_monthly_reminder(bot):
    """Отправка ежемесячного напоминания"""
    try:
        tasks = await trello_service.get_monthly_tasks()
        
        if not tasks:
            message = "🎉 На этот месяц все задачи запланированы и под контролем!"
            await bot.send_message(CHAT_ID, message)
            return
        
        # Формируем сообщение с задачами
        message = "📋 **Задачи на этот месяц:**\n\n"
        
        for task in tasks:
            message += (
                f"• **{task['name']}**\n"
                f"  Дедлайн: {task['due_date'].strftime('%d.%m.%Y')}\n"
                f"  Осталось дней: {task['days_left']}\n"
                f"  [Ссылка на задачу]({task['url']})\n\n"
            )
        
        message += "Не забудьте выполнить задачи вовремя! ⏰"
        
        await bot.send_message(
            chat_id=CHAT_ID,
            text=message,
            disable_web_page_preview=True
        )
    except Exception as e:
        logger.error(f"Ошибка при отправке месячного напоминания: {str(e)}")


# Handler on command /monthly_tasks
@router.message(F.text == "📅 Задачи на месяц")
@router.message(Command("monthly_tasks"))
async def cmd_monthly_tasks(message: Message):
    try:
        await message.answer("🔄 Запрашиваю информацию о задачах на месяц...")
        await send_monthly_reminder(message.bot)
    except Exception as e:
        print(f"Ошибка в команде monthly_tasks: {str(e)}")
        await message.answer("❌ Произошла ошибка при получении данных. Попробуйте позже.")


# Handler on command /tasks
@router.message(Command("tasks"))
async def get_trello_tasks(message: Message):
    """
    Get all tasks from board
    Args:
        message (Message): _description_
    """
    url: str = f"https://api.trello.com/1/boards/{BOARD_ID}/cards"
    params = {
        "key": TRELLO_API_KEY,
        "token": TRELLO_TOKEN,
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        cards = response.json()

        if not cards:
            await message.answer("Задачи не найдены.")
            return

        tasks_text = "**Ваши задачи:**\n\n"
        for card in cards:
            task_name = card["name"]
            desc = card["desc"][:100] + "..." if len(card["desc"]) > 100 else card["desc"] or "—"
            due_date = card["due"] and f"Дедлайн: {card['due'][:10]}" or "Без дедлайна"

            tasks_text += f"📌 **{task_name}**\n{desc}\n{due_date}\n\n"

        await message.answer(tasks_text)

    except requests.RequestException as e:
        await message.answer(f"Ошибка при получении задач: {str(e)}")


@router.message(F.text == "👥 Мои задачи")
async def cmd_my_tasks(message: Message):
    """Обработчик команды показа моих задач"""
    try:
        # Здесь будет логика получения задач пользователя
        await message.answer(
            "🔍 Ищу задачи, назначенные на вас...",
            reply_markup=ReplyKeyboardRemove()
        )
        
        # Заглушка - в реальности здесь будет запрос к Trello API
        await message.answer(
            "Захардкожено\n\n"
            "✅ На этой неделе у вас 3 задачи:\n\n"
            "1. Задача 1 - до 15.12.2023\n"
            "2. Задача 2 - до 20.12.2023\n"
            "3. Задача 3 - до 25.12.2023",
            reply_markup=get_inline_tasks_keyboard()
        )
    except Exception as e:
        logger.error(f"Ошибка при получении задач пользователя: {str(e)}")
        await message.answer(
            "❌ Не удалось получить ваши задачи. Попробуйте позже.",
            reply_markup=get_main_reply_keyboard()
        )


@router.message(F.text == "⚙️ Настройки")
async def cmd_settings(message: Message):
    """Обработчик команды настроек"""
    await message.answer(
        "⚙️ **Настройки бота:**\n\n"
        "Здесь вы можете настроить параметры уведомлений и интеграции с Trello.",
        reply_markup=get_settings_keyboard()
    )
