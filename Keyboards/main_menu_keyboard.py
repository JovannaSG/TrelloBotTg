from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
from aiogram.utils.keyboard import (
    ReplyKeyboardBuilder,
    InlineKeyboardBuilder
)


def get_main_reply_keyboard() -> ReplyKeyboardMarkup:
    """Основная reply-клавиатура с основными командами"""
    builder = ReplyKeyboardBuilder()
    
    builder.row(
        KeyboardButton(text="📅 Задачи на месяц"),
        KeyboardButton(text="❓ Помощь")
    )
    builder.row(
        KeyboardButton(text="👥 Мои задачи"),
        KeyboardButton(text="⚙️ Настройки")
    )
    
    return builder.as_markup(
        resize_keyboard=True,
        one_time_keyboard=False,
        input_field_placeholder="Выберите действие..."
    )


def get_inline_tasks_keyboard() -> InlineKeyboardMarkup:
    """Inline-клавиатура для действий с задачами"""
    builder = InlineKeyboardBuilder()
    
    builder.row(
        InlineKeyboardButton(
            text="✅ Отметить выполненной",
            callback_data="task_done"
        )
    )
    builder.row(
        InlineKeyboardButton(
            text="📝 Добавить комментарий",
            callback_data="add_comment"
        ),
        InlineKeyboardButton(
            text="⏰ Перенести дедлайн",
            callback_data="reschedule"
        )
    )
    
    return builder.as_markup(
        resize_keyboard=True,
        one_time_keyboard=False,
        input_field_placeholder="Выберите действие..."
    )


def get_confirmation_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура для подтверждения действий"""
    builder = InlineKeyboardBuilder()
    
    builder.row(
        InlineKeyboardButton(
            text="✅ Да",
            callback_data="confirm_yes"
        ),
        InlineKeyboardButton(
            text="❌ Нет",
            callback_data="confirm_no"
        )
    )
    
    return builder.as_markup(
        resize_keyboard=True,
        one_time_keyboard=False,
        input_field_placeholder="Выберите действие..."
    )


def get_month_selection_keyboard() -> InlineKeyboardMarkup:
    months: list[tuple[int, str]] = [
        (1, "Январь"), (2, "Февраль"), (3, "Март"), (4, "Апрель"),
        (5, "Май"), (6, "Июнь"), (7, "Июль"), (8, "Август"),
        (9, "Сентябрь"), (10, "Октябрь"), (11, "Ноябрь"), (12, "Декабрь")
    ]
    
    builder = InlineKeyboardBuilder()
    
    # Добавляем кнопки месяцев
    for month_num, month_name in months:
        builder.button(text=month_name, callback_data=f"month_{month_num}")
    
    # Добавляем кнопку для текущего месяца
    builder.button(text="📅 Текущий месяц", callback_data="month_current")
    
    # 4 ряда по 3 кнопки, затем 1 кнопка
    builder.adjust(3, 3, 3, 3, 1)
    
    return builder.as_markup()


def get_settings_keyboard():
    """Клавиатура для настроек"""
    builder = InlineKeyboardBuilder()
    
    builder.row(
        InlineKeyboardButton(
            text="🕐 Изменить время напоминаний",
            callback_data="change_reminder_time"
        )
    )
    builder.row(
        InlineKeyboardButton(
            text="🔔 Включить/выключить уведомления",
            callback_data="toggle_notifications"
        )
    )
    builder.row(
        InlineKeyboardButton(
            text="👤 Связать аккаунт Trello",
            callback_data="link_trello"
        )
    )
    
    return builder.as_markup()
