"""Pydantic схемы."""

from app.schemas.score import (
    ScoreBase,
    ScoreCreate,
    ScoreResponse,
    ScoresListResponse,
    SubjectEnum,
)
from app.schemas.student import (
    StudentBase,
    StudentCreate,
    StudentResponse,
    StudentUpdate,
)
from app.schemas.student import StudentWithScores  # noqa: F811

StudentWithScores.model_rebuild()

__all__ = [
    "StudentBase",
    "StudentCreate",
    "StudentUpdate",
    "StudentResponse",
    "StudentWithScores",
    "ScoreBase",
    "ScoreCreate",
    "ScoreResponse",
    "ScoresListResponse",
    "SubjectEnum",
]
