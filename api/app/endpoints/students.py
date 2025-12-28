"""Эндпоинты для работы с учениками."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.logging import get_logger
from app.db.session import get_db
from app.schemas import StudentCreate, StudentResponse, StudentWithScores
from app.services import StudentService

logger = get_logger(__name__)
router = APIRouter()


@router.post(
    "/",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new student",
    description="Register a new student with their Telegram ID and name.",
)
async def create_student(
    student_data: StudentCreate,
    db: AsyncSession = Depends(get_db),
) -> StudentResponse:
    """Создать нового ученика."""
    existing_student = await StudentService.get_student_by_telegram_id(
        db, student_data.telegram_id
    )

    if existing_student:
        logger.warning(f"Student already exists: {student_data.telegram_id}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Student with telegram_id {student_data.telegram_id} already exists",
        )

    student = await StudentService.create_student(db, student_data)
    return StudentResponse.model_validate(student)


@router.get(
    "/{telegram_id}",
    response_model=StudentWithScores,
    summary="Get student by Telegram ID",
    description="Retrieve student information and their scores by Telegram ID.",
)
async def get_student(
    telegram_id: int,
    db: AsyncSession = Depends(get_db),
) -> StudentWithScores:
    """Получить ученика по telegram ID."""
    student = await StudentService.get_student_by_telegram_id(
        db, telegram_id, with_scores=True
    )

    if not student:
        logger.warning(f"Student not found: {telegram_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with telegram_id {telegram_id} not found",
        )

    return StudentWithScores.model_validate(student)
