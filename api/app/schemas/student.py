"""Схемы для работы с учениками."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class StudentBase(BaseModel):
    """Базовая схема ученика."""

    telegram_id: int = Field(..., description="Telegram user ID", gt=0)
    first_name: str = Field(..., description="First name", min_length=1, max_length=100)
    last_name: str = Field(..., description="Last name", min_length=1, max_length=100)


class StudentCreate(StudentBase):
    """Схема для создания ученика."""

    pass


class StudentUpdate(BaseModel):
    """Схема для обновления ученика."""

    first_name: str | None = Field(None, min_length=1, max_length=100)
    last_name: str | None = Field(None, min_length=1, max_length=100)


class StudentResponse(StudentBase):
    """Схема для ответа с учеником."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


class StudentWithScores(StudentResponse):
    """Схема для ученика с баллами."""

    scores: list["ScoreResponse"] = []  # type: ignore
