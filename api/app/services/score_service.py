"""Сервис для бизнес-логики работы с баллами."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Score
from app.schemas import ScoreCreate


class ScoreService:
    """Сервис для управления баллами."""

    @staticmethod
    async def upsert_score(
        db: AsyncSession, student_id: int, score_data: ScoreCreate
    ) -> Score:
        """Создать или обновить балл ученика."""
        query = select(Score).where(
            Score.student_id == student_id, Score.subject == score_data.subject
        )
        result = await db.execute(query)
        existing_score = result.scalar_one_or_none()

        if existing_score:
            existing_score.score = score_data.score
            await db.flush()
            await db.refresh(existing_score)
            return existing_score
        else:
            score = Score(
                student_id=student_id,
                subject=score_data.subject,
                score=score_data.score,
            )
            db.add(score)
            await db.flush()
            await db.refresh(score)
            return score

    @staticmethod
    async def get_student_scores(db: AsyncSession, student_id: int) -> list[Score]:
        """Получить все баллы ученика."""
        query = (
            select(Score)
            .where(Score.student_id == student_id)
            .order_by(Score.subject)
        )
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def get_score_by_subject(
        db: AsyncSession, student_id: int, subject: str
    ) -> Score | None:
        """Получить конкретный балл по предмету."""
        query = select(Score).where(
            Score.student_id == student_id, Score.subject == subject
        )
        result = await db.execute(query)
        return result.scalar_one_or_none()

    @staticmethod
    async def delete_score(db: AsyncSession, score: Score) -> None:
        """Удалить балл."""
        await db.delete(score)
        await db.flush()
