"""Состояния FSM для процесса ввода баллов."""

from aiogram.fsm.state import State, StatesGroup


class ScoreEntryStates(StatesGroup):
    """Состояния для ввода баллов."""

    waiting_for_subject = State()
    waiting_for_score = State()
