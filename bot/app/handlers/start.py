"""Обработчик команды /start."""

from typing import Any

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from app.keyboards import get_main_menu_keyboard
from app.services import api_client

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    """Обработать команду /start."""
    user_id: int = message.from_user.id

    student: dict[str, Any] | None = await api_client.get_student(user_id)
    is_registered: bool = student is not None

    if is_registered:
        name: str = student["first_name"]
        text: str = (
            f"Привет, {name}!\n\n"
            f"Ты уже зарегистрирован в системе.\n\n"
            f"Выбери действие:"
        )
    else:
        text = (
            "Привет! Я бот для сбора баллов ЕГЭ.\n\n"
            "Для начала работы необходимо зарегистрироваться.\n\n"
            "Нажми кнопку 'Регистрация' или используй команду /register"
        )

    await message.answer(text, reply_markup=get_main_menu_keyboard(is_registered))
