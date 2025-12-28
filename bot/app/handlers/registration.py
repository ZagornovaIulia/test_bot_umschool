"""Обработчики регистрации."""

from typing import Any

import httpx
from aiogram import F, Router
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.keyboards import get_cancel_keyboard, get_main_menu_keyboard
from app.services import api_client
from app.states import RegistrationStates

router = Router()


@router.message(Command("register"))
@router.message(F.text == "Регистрация")
async def cmd_register(message: Message, state: FSMContext) -> None:
    """Обработать начало регистрации."""
    user_id: int = message.from_user.id

    student: dict[str, Any] | None = await api_client.get_student(user_id)
    if student:
        await message.answer(
            "Ты уже зарегистрирован!",
            reply_markup=get_main_menu_keyboard(is_registered=True),
        )
        return

    await state.set_state(RegistrationStates.waiting_for_first_name)
    await message.answer(
        "Давай начнем регистрацию!\n\nВведи своё имя:",
        reply_markup=get_cancel_keyboard(),
    )


@router.message(RegistrationStates.waiting_for_first_name)
async def process_first_name(message: Message, state: FSMContext) -> None:
    """Обработать ввод имени."""
    if message.text == "Отмена":
        await state.clear()
        await message.answer(
            "Регистрация отменена.",
            reply_markup=get_main_menu_keyboard(is_registered=False),
        )
        return

    first_name: str = message.text.strip()

    if not first_name or len(first_name) > 100:
        await message.answer("Пожалуйста, введи корректное имя (до 100 символов):")
        return

    await state.update_data(first_name=first_name)
    await state.set_state(RegistrationStates.waiting_for_last_name)
    await message.answer(
        f"Отлично, {first_name}!\n\nТеперь введи свою фамилию:",
        reply_markup=get_cancel_keyboard(),
    )


@router.message(RegistrationStates.waiting_for_last_name)
async def process_last_name(message: Message, state: FSMContext) -> None:
    """Обработать ввод фамилии и завершить регистрацию."""
    if message.text == "Отмена":
        await state.clear()
        await message.answer(
            "Регистрация отменена.",
            reply_markup=get_main_menu_keyboard(is_registered=False),
        )
        return

    last_name: str = message.text.strip()

    if not last_name or len(last_name) > 100:
        await message.answer("Пожалуйста, введи корректную фамилию (до 100 символов):")
        return

    data: dict[str, Any] = await state.get_data()
    first_name: str = data["first_name"]
    user_id: int = message.from_user.id

    try:
        await api_client.create_student(
            telegram_id=user_id,
            first_name=first_name,
            last_name=last_name,
        )

        await message.answer(
            f"Регистрация завершена!\n\n"
            f"Имя: {first_name}\n"
            f"Фамилия: {last_name}\n\n"
            f"Теперь ты можешь вносить свои баллы ЕГЭ.",
            reply_markup=get_main_menu_keyboard(is_registered=True),
        )

    except httpx.HTTPStatusError:
        await message.answer(
            "Произошла ошибка при регистрации. Попробуй позже.",
            reply_markup=get_main_menu_keyboard(is_registered=False),
        )

    finally:
        await state.clear()
