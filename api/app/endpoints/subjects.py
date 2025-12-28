"""Эндпоинты для работы с предметами."""

from fastapi import APIRouter

from app.schemas import SubjectEnum

router = APIRouter()


@router.get(
    "/",
    response_model=list[str],
    summary="Get available subjects",
    description="Retrieve the list of all available EGE subjects.",
)
async def get_subjects() -> list[str]:
    """Получить список доступных предметов ЕГЭ."""
    return [subject.value for subject in SubjectEnum]
