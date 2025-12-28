"""Обработчики просмотра баллов."""

from typing import Any

import httpx
from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

from app.keyboards import get_main_menu_keyboard
from app.services import api_client

router = Router()


@router.message(Command("view_scores"))
@router.message(F.text == "Мои баллы")
async def cmd_view_scores(message: Message) -> None:
    """Обработать команду просмотра баллов."""
    user_id: int = message.from_user.id

    student: dict[str, Any] | None = await api_client.get_student(user_id)
    if not student:
        await message.answer(
            "Сначала необходимо зарегистрироваться!\n\nИспользуй команду /register",
            reply_markup=get_main_menu_keyboard(is_registered=False),
        )
        return

    try:
        data: dict[str, Any] = await api_client.get_scores(user_id)
        scores: list[dict[str, Any]] = data.get("scores", [])

        if not scores:
            await message.answer(
                "У тебя пока нет сохранённых баллов.\n\n"
                "Используй команду /enter_scores чтобы добавить баллы.",
                reply_markup=get_main_menu_keyboard(is_registered=True),
            )
            return

        text: str = f"Твои баллы ЕГЭ:\n\n"

        for score in scores:
            text += f"{score['subject']}: {score['score']} баллов\n"

        await message.answer(
            text, reply_markup=get_main_menu_keyboard(is_registered=True)
        )

    except httpx.RequestError:
        await message.answer(
            "Произошла ошибка. Попробуй позже.",
            reply_markup=get_main_menu_keyboard(is_registered=True),
        )
