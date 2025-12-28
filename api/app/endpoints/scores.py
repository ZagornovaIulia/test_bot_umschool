"""Эндпоинты для работы с баллами."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.logging import get_logger
from app.db.session import get_db
from app.schemas import ScoreCreate, ScoreResponse, ScoresListResponse
from app.services import ScoreService, StudentService

logger = get_logger(__name__)
router = APIRouter()


@router.post(
    "/",
    response_model=ScoreResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Add or update a score",
    description="Create a new score or update existing one for a student.",
)
async def upsert_score(
    score_data: ScoreCreate,
    db: AsyncSession = Depends(get_db),
) -> ScoreResponse:
    """Создать или обновить балл."""
    student = await StudentService.get_student_by_telegram_id(
        db, score_data.telegram_id
    )

    if not student:
        logger.warning(f"Student not found for score: {score_data.telegram_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with telegram_id {score_data.telegram_id} not found",
        )

    score = await ScoreService.upsert_score(db, student.id, score_data)
    return ScoreResponse.model_validate(score)


@router.get(
    "/{telegram_id}",
    response_model=ScoresListResponse,
    summary="Get all scores for a student",
    description="Retrieve all EGE scores for a student by their Telegram ID.",
)
async def get_student_scores(
    telegram_id: int,
    db: AsyncSession = Depends(get_db),
) -> ScoresListResponse:
    """Получить все баллы ученика."""
    student = await StudentService.get_student_by_telegram_id(db, telegram_id)

    if not student:
        logger.warning(f"Student not found: {telegram_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with telegram_id {telegram_id} not found",
        )

    scores = await ScoreService.get_student_scores(db, student.id)

    return ScoresListResponse(
        telegram_id=telegram_id,
        student_name=f"{student.first_name} {student.last_name}",
        scores=[ScoreResponse.model_validate(score) for score in scores],
    )
