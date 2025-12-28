"""Пакет для работы с базой данных."""

from app.db.base import Base
from app.db.models import Score, Student
from app.db.session import get_db

__all__ = ["Base", "Student", "Score", "get_db"]
