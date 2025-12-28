"""Модель балла в базе данных."""

from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin

if TYPE_CHECKING:
    from app.db.models.student import Student


class Score(Base, TimestampMixin):
    """Модель балла для результатов ЕГЭ."""

    __tablename__ = "scores"
    __table_args__ = (
        UniqueConstraint("student_id", "subject", name="uix_student_subject"),
        CheckConstraint("score >= 0 AND score <= 100", name="ck_score_range"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    student_id: Mapped[int] = mapped_column(
        ForeignKey("students.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    subject: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    score: Mapped[int] = mapped_column(Integer, nullable=False)

    student: Mapped["Student"] = relationship("Student", back_populates="scores")

    def __repr__(self) -> str:
        return f"<Score {self.subject}: {self.score} (Student ID: {self.student_id})>"
