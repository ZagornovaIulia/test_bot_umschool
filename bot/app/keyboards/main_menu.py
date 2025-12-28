"""Клавиатуры главного меню."""

from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


def get_main_menu_keyboard(is_registered: bool = False) -> ReplyKeyboardMarkup:
    """Получить главную клавиатуру меню."""
    buttons: list[list[KeyboardButton]] = []

    if not is_registered:
        buttons.append([KeyboardButton(text="Регистрация")])
    else:
        buttons.append([KeyboardButton(text="Ввести баллы")])
        buttons.append([KeyboardButton(text="Мои баллы")])

    return ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True,
        one_time_keyboard=False,
    )


def get_cancel_keyboard() -> ReplyKeyboardMarkup:
    """Получить клавиатуру с кнопкой отмены."""
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Отмена")]],
        resize_keyboard=True,
    )
