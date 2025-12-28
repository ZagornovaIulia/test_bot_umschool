"""API роутер."""

from fastapi import APIRouter

from app.endpoints import scores, students, subjects

api_router = APIRouter()

api_router.include_router(students.router, prefix="/students", tags=["students"])
api_router.include_router(scores.router, prefix="/scores", tags=["scores"])
api_router.include_router(subjects.router, prefix="/subjects", tags=["subjects"])
