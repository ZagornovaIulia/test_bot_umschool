"""Клавиатуры выбора предметов."""

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_subjects_keyboard(subjects: list[str]) -> InlineKeyboardMarkup:
    """Получить inline клавиатуру с предметами."""
    buttons: list[list[InlineKeyboardButton]] = []

    for subject in subjects:
        buttons.append(
            [InlineKeyboardButton(text=subject, callback_data=f"subject:{subject}")]
        )

    return InlineKeyboardMarkup(inline_keyboard=buttons)
