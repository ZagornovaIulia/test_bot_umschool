"""Тесты для эндпоинтов работы с учениками."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_student(client: AsyncClient) -> None:
    """Тест создания ученика."""
    student_data = {
        "telegram_id": 123456789,
        "first_name": "Иван",
        "last_name": "Иванов",
    }

    response = await client.post("/api/students/", json=student_data)

    assert response.status_code == 201
    data = response.json()
    assert data["telegram_id"] == student_data["telegram_id"]
    assert data["first_name"] == student_data["first_name"]
    assert data["last_name"] == student_data["last_name"]
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data


@pytest.mark.asyncio
async def test_create_student_duplicate(client: AsyncClient) -> None:
    """Тест создания дубликата ученика."""
    student_data = {
        "telegram_id": 123456789,
        "first_name": "Иван",
        "last_name": "Иванов",
    }

    response1 = await client.post("/api/students/", json=student_data)
    assert response1.status_code == 201

    response2 = await client.post("/api/students/", json=student_data)
    assert response2.status_code == 409


@pytest.mark.asyncio
async def test_get_student(client: AsyncClient) -> None:
    """Тест получения ученика."""
    student_data = {
        "telegram_id": 123456789,
        "first_name": "Иван",
        "last_name": "Иванов",
    }
    await client.post("/api/students/", json=student_data)

    response = await client.get("/api/students/123456789")

    assert response.status_code == 200
    data = response.json()
    assert data["telegram_id"] == student_data["telegram_id"]
    assert data["first_name"] == student_data["first_name"]
    assert data["last_name"] == student_data["last_name"]
    assert "scores" in data
    assert isinstance(data["scores"], list)


@pytest.mark.asyncio
async def test_get_student_not_found(client: AsyncClient) -> None:
    """Тест получения несуществующего ученика."""
    response = await client.get("/api/students/999999999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_create_student_invalid_data(client: AsyncClient) -> None:
    """Тест создания ученика с невалидными данными."""
    invalid_data = {
        "telegram_id": 123456789,
        "first_name": "Иван",
    }

    response = await client.post("/api/students/", json=invalid_data)
    assert response.status_code == 422
