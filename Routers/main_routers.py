from aiogram import Router, types, F
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import default_state

from Keyboards.main_menu_keyboard import (
    get_main_reply_keyboard,
    get_inline_tasks_keyboard,
    get_month_selection_keyboard
)

router = Router()


# Handler on command /start
@router.message(Command("start"))
async def start_command(message: types.Message):
    welcome_text: str = (
        "👋 Привет! Я бот для управления задачами в Trello.\n\n"
        "Я помогу вам:\n"
        "• 📅 Следить за месячными задачами\n"
        "• ⏰ Получать напоминания о дедлайнах\n"
        "• ✅ Отслеживать выполнение задач\n\n"
        "Используйте кнопки ниже для навигации:"
    )
    
    await message.answer(
        welcome_text,
        reply_markup=get_main_reply_keyboard()
    )

# Handler on command /help 
@router.message(F.text == "❓ Помощь")
@router.message(Command("help"))
async def cmd_help(message: types.Message):
    help_text = (
        "ℹ️ <b>Справка по командам:</b>\n\n"
        "<b>Основные команды:</b>\n"
        "/start - начать работу с ботом\n"
        "/help - показать эту справку\n"
        "/monthly_tasks - задачи на месяц\n\n"
        
        "<b>Управление через кнопки:</b>\n"
        "📅 Задачи на месяц - показать задачи текущего месяца\n"
        "👥 Мои задачи - показать задачи, назначенные на вас\n"
        "⚙️ Настройки - настроить параметры бота\n\n"
        
        "<b>Для администраторов:</b>\n"
        "/admin_stats - статистика по задачам\n"
        "/setup_reminders - настройка напоминаний"
    )
    
    await message.answer(
        help_text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_main_reply_keyboard()
    )


# catch callback data, when keyboard button was clicked
@router.callback_query(F.data == "back_to_default_state")
async def back_to_main(
    callback: types.CallbackQuery,
    state: FSMContext
) -> None:
    await state.set_state(default_state)
    await callback.message.answer(text="Выберите действие")
    await callback.answer()


# catch "Отмена" message
@router.message(F.text == "Отмена")
async def cancel(
    message: types.Message,
    state: FSMContext
) -> None:
    await state.set_state(default_state)
    await message.answer(text="Выберите действие")
