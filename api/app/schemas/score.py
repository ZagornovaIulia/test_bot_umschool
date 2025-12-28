"""Схемы для работы с баллами."""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator


class SubjectEnum(str, Enum):
    """Доступные предметы ЕГЭ."""

    MATH = "Математика"
    RUSSIAN = "Русский язык"
    PHYSICS = "Физика"
    CHEMISTRY = "Химия"
    BIOLOGY = "Биология"
    HISTORY = "История"
    SOCIAL_STUDIES = "Обществознание"
    INFORMATICS = "Информатика"
    LITERATURE = "Литература"
    GEOGRAPHY = "География"
    ENGLISH = "Английский язык"


class ScoreBase(BaseModel):
    """Базовая схема балла."""

    subject: str = Field(..., description="Subject name")
    score: int = Field(..., description="Score value", ge=0, le=100)

    @field_validator("subject")
    @classmethod
    def validate_subject(cls, v: str) -> str:
        """Проверить, что предмет находится в списке разрешенных."""
        valid_subjects = [s.value for s in SubjectEnum]
        if v not in valid_subjects:
            raise ValueError(f"Subject must be one of: {', '.join(valid_subjects)}")
        return v


class ScoreCreate(ScoreBase):
    """Схема для создания/обновления балла."""

    telegram_id: int = Field(..., description="Student's Telegram ID", gt=0)


class ScoreResponse(ScoreBase):
    """Схема для ответа с баллом."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    student_id: int
    created_at: datetime
    updated_at: datetime


class ScoresListResponse(BaseModel):
    """Схема для ответа со списком баллов."""

    telegram_id: int
    student_name: str
    scores: list[ScoreResponse]
