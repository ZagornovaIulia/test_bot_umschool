"""Обработчики ввода баллов."""

from typing import Any

import httpx
from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.keyboards import get_cancel_keyboard, get_main_menu_keyboard, get_subjects_keyboard
from app.services import api_client
from app.states import ScoreEntryStates

router = Router()


@router.message(Command("enter_scores"))
@router.message(F.text == "Ввести баллы")
async def cmd_enter_scores(message: Message, state: FSMContext) -> None:
    """Обработать начало ввода баллов."""
    user_id: int = message.from_user.id

    student: dict[str, Any] | None = await api_client.get_student(user_id)
    if not student:
        await message.answer(
            "Сначала необходимо зарегистрироваться!\n\nИспользуй команду /register",
            reply_markup=get_main_menu_keyboard(is_registered=False),
        )
        return

    try:
        subjects: list[str] = await api_client.get_subjects()
        await state.set_state(ScoreEntryStates.waiting_for_subject)
        await message.answer(
            "Выбери предмет:",
            reply_markup=get_cancel_keyboard(),
        )
        await message.answer(
            "Нажми на нужный предмет:",
            reply_markup=get_subjects_keyboard(subjects),
        )
    except httpx.RequestError:
        await message.answer(
            "Произошла ошибка. Попробуй позже.",
            reply_markup=get_main_menu_keyboard(is_registered=True),
        )


@router.callback_query(ScoreEntryStates.waiting_for_subject, F.data.startswith("subject:"))
async def process_subject_selection(callback: CallbackQuery, state: FSMContext) -> None:
    """Обработать выбор предмета."""
    subject: str = callback.data.split(":", 1)[1]

    await state.update_data(subject=subject)
    await state.set_state(ScoreEntryStates.waiting_for_score)

    await callback.message.edit_text(f"Предмет: {subject}")
    await callback.message.answer(
        f"Введи балл по предмету '{subject}' (0-100):",
        reply_markup=get_cancel_keyboard(),
    )
    await callback.answer()


@router.message(ScoreEntryStates.waiting_for_subject)
@router.message(ScoreEntryStates.waiting_for_score)
async def process_cancel(message: Message, state: FSMContext) -> None:
    """Обработать кнопку отмены."""
    if message.text == "Отмена":
        await state.clear()
        await message.answer(
            "Ввод баллов отменён.",
            reply_markup=get_main_menu_keyboard(is_registered=True),
        )
        return

    current_state: str | None = await state.get_state()
    if current_state == ScoreEntryStates.waiting_for_score:
        await process_score_input(message, state)


async def process_score_input(message: Message, state: FSMContext) -> None:
    """Обработать ввод балла."""
    try:
        score: int = int(message.text.strip())

        if not 0 <= score <= 100:
            await message.answer("Балл должен быть от 0 до 100. Попробуй ещё раз:")
            return

        data: dict[str, Any] = await state.get_data()
        subject: str = data["subject"]
        user_id: int = message.from_user.id

        try:
            await api_client.upsert_score(
                telegram_id=user_id,
                subject=subject,
                score=score,
            )

            await message.answer(
                f"Балл сохранён!\n\n"
                f"Предмет: {subject}\n"
                f"Балл: {score}",
                reply_markup=get_main_menu_keyboard(is_registered=True),
            )

        except httpx.HTTPStatusError:
            await message.answer(
                "Произошла ошибка при сохранении балла. Попробуй позже.",
                reply_markup=get_main_menu_keyboard(is_registered=True),
            )

        finally:
            await state.clear()

    except ValueError:
        await message.answer("Пожалуйста, введи число от 0 до 100:")
