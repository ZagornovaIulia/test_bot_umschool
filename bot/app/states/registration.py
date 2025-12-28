"""Состояния FSM для процесса регистрации."""

from aiogram.fsm.state import State, StatesGroup


class RegistrationStates(StatesGroup):
    """Состояния для регистрации ученика."""

    waiting_for_first_name = State()
    waiting_for_last_name = State()
