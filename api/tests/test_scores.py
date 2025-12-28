"""Тесты для работы с баллами."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_upsert_score_create(client: AsyncClient) -> None:
    """Тест создания нового балла."""
    student_data = {
        "telegram_id": 123456789,
        "first_name": "Иван",
        "last_name": "Иванов",
    }
    await client.post("/api/students/", json=student_data)

    score_data = {
        "telegram_id": 123456789,
        "subject": "Математика",
        "score": 95,
    }

    response = await client.post("/api/scores/", json=score_data)

    assert response.status_code == 201
    data = response.json()
    assert data["subject"] == score_data["subject"]
    assert data["score"] == score_data["score"]
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data


@pytest.mark.asyncio
async def test_upsert_score_update(client: AsyncClient) -> None:
    """Тест обновления существующего балла."""
    student_data = {
        "telegram_id": 123456789,
        "first_name": "Иван",
        "last_name": "Иванов",
    }
    await client.post("/api/students/", json=student_data)

    score_data = {
        "telegram_id": 123456789,
        "subject": "Математика",
        "score": 85,
    }
    await client.post("/api/scores/", json=score_data)

    updated_score_data = {
        "telegram_id": 123456789,
        "subject": "Математика",
        "score": 95,
    }

    response = await client.post("/api/scores/", json=updated_score_data)

    assert response.status_code == 201
    data = response.json()
    assert data["score"] == 95


@pytest.mark.asyncio
async def test_upsert_score_student_not_found(client: AsyncClient) -> None:
    """Тест создания балла для несуществующего ученика."""
    score_data = {
        "telegram_id": 999999999,
        "subject": "Математика",
        "score": 95,
    }

    response = await client.post("/api/scores/", json=score_data)
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_get_student_scores(client: AsyncClient) -> None:
    """Тест получения всех баллов ученика."""
    student_data = {
        "telegram_id": 123456789,
        "first_name": "Иван",
        "last_name": "Иванов",
    }
    await client.post("/api/students/", json=student_data)

    scores = [
        {"telegram_id": 123456789, "subject": "Математика", "score": 95},
        {"telegram_id": 123456789, "subject": "Русский язык", "score": 88},
        {"telegram_id": 123456789, "subject": "Физика", "score": 92},
    ]

    for score in scores:
        await client.post("/api/scores/", json=score)

    response = await client.get("/api/scores/123456789")

    assert response.status_code == 200
    data = response.json()
    assert data["telegram_id"] == 123456789
    assert "student_name" in data
    assert len(data["scores"]) == 3


@pytest.mark.asyncio
async def test_get_scores_student_not_found(client: AsyncClient) -> None:
    """Тест получения баллов несуществующего ученика."""
    response = await client.get("/api/scores/999999999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_upsert_score_invalid_subject(client: AsyncClient) -> None:
    """Тест создания балла с невалидным предметом."""
    student_data = {
        "telegram_id": 123456789,
        "first_name": "Иван",
        "last_name": "Иванов",
    }
    await client.post("/api/students/", json=student_data)

    score_data = {
        "telegram_id": 123456789,
        "subject": "Несуществующий предмет",
        "score": 95,
    }

    response = await client.post("/api/scores/", json=score_data)
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_upsert_score_invalid_score_range(client: AsyncClient) -> None:
    """Тест создания балла с невалидным диапазоном баллов."""
    student_data = {
        "telegram_id": 123456789,
        "first_name": "Иван",
        "last_name": "Иванов",
    }
    await client.post("/api/students/", json=student_data)

    score_data = {
        "telegram_id": 123456789,
        "subject": "Математика",
        "score": 150,
    }

    response = await client.post("/api/scores/", json=score_data)
    assert response.status_code == 422
