"""Сервис для бизнес-логики работы с учениками."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.db.models import Student
from app.schemas import StudentCreate, StudentUpdate


class StudentService:
    """Сервис для управления учениками."""

    @staticmethod
    async def create_student(
        db: AsyncSession, student_data: StudentCreate
    ) -> Student:
        """Создать нового ученика."""
        student = Student(
            telegram_id=student_data.telegram_id,
            first_name=student_data.first_name,
            last_name=student_data.last_name,
        )
        db.add(student)
        await db.flush()
        await db.refresh(student)
        return student

    @staticmethod
    async def get_student_by_telegram_id(
        db: AsyncSession, telegram_id: int, with_scores: bool = False
    ) -> Student | None:
        """Получить ученика по telegram ID."""
        query = select(Student).where(Student.telegram_id == telegram_id)

        if with_scores:
            query = query.options(selectinload(Student.scores))

        result = await db.execute(query)
        return result.scalar_one_or_none()

    @staticmethod
    async def get_student_by_id(
        db: AsyncSession, student_id: int, with_scores: bool = False
    ) -> Student | None:
        """Получить ученика по ID."""
        query = select(Student).where(Student.id == student_id)

        if with_scores:
            query = query.options(selectinload(Student.scores))

        result = await db.execute(query)
        return result.scalar_one_or_none()

    @staticmethod
    async def update_student(
        db: AsyncSession, student: Student, student_data: StudentUpdate
    ) -> Student:
        """Обновить информацию об ученике."""
        update_data = student_data.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            setattr(student, field, value)

        await db.flush()
        await db.refresh(student)
        return student

    @staticmethod
    async def delete_student(db: AsyncSession, student: Student) -> None:
        """Удалить ученика."""
        await db.delete(student)
        await db.flush()
