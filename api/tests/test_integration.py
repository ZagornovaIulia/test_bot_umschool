"""Интеграционные тесты для полного рабочего процесса."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_full_student_workflow(client: AsyncClient) -> None:
    """Тест полного рабочего процесса: регистрация ученика, добавление баллов, просмотр баллов."""
    telegram_id = 987654321

    student_data = {
        "telegram_id": telegram_id,
        "first_name": "Мария",
        "last_name": "Петрова",
    }

    response = await client.post("/api/students/", json=student_data)
    assert response.status_code == 201
    student = response.json()
    assert student["telegram_id"] == telegram_id

    response = await client.get(f"/api/students/{telegram_id}")
    assert response.status_code == 200
    data = response.json()
    assert len(data["scores"]) == 0

    score1 = {
        "telegram_id": telegram_id,
        "subject": "Математика",
        "score": 92,
    }
    response = await client.post("/api/scores/", json=score1)
    assert response.status_code == 201

    score2 = {
        "telegram_id": telegram_id,
        "subject": "Физика",
        "score": 88,
    }
    response = await client.post("/api/scores/", json=score2)
    assert response.status_code == 201

    response = await client.get(f"/api/scores/{telegram_id}")
    assert response.status_code == 200
    scores_data = response.json()
    assert scores_data["telegram_id"] == telegram_id
    assert scores_data["student_name"] == "Мария Петрова"
    assert len(scores_data["scores"]) == 2

    subjects = {s["subject"]: s["score"] for s in scores_data["scores"]}
    assert subjects["Математика"] == 92
    assert subjects["Физика"] == 88

    updated_score = {
        "telegram_id": telegram_id,
        "subject": "Математика",
        "score": 95,
    }
    response = await client.post("/api/scores/", json=updated_score)
    assert response.status_code == 201

    response = await client.get(f"/api/scores/{telegram_id}")
    assert response.status_code == 200
    scores_data = response.json()
    assert len(scores_data["scores"]) == 2
    subjects = {s["subject"]: s["score"] for s in scores_data["scores"]}
    assert subjects["Математика"] == 95

    response = await client.get(f"/api/students/{telegram_id}")
    assert response.status_code == 200
    student_data = response.json()
    assert len(student_data["scores"]) == 2


@pytest.mark.asyncio
async def test_multiple_students_isolation(client: AsyncClient) -> None:
    """Тест правильной изоляции баллов между учениками."""
    student1 = {
        "telegram_id": 111111111,
        "first_name": "Студент",
        "last_name": "Один",
    }
    await client.post("/api/students/", json=student1)

    student2 = {
        "telegram_id": 222222222,
        "first_name": "Студент",
        "last_name": "Два",
    }
    await client.post("/api/students/", json=student2)

    score1 = {
        "telegram_id": 111111111,
        "subject": "Математика",
        "score": 90,
    }
    await client.post("/api/scores/", json=score1)

    score2 = {
        "telegram_id": 222222222,
        "subject": "Математика",
        "score": 85,
    }
    await client.post("/api/scores/", json=score2)

    response1 = await client.get("/api/scores/111111111")
    assert response1.status_code == 200
    data1 = response1.json()
    assert len(data1["scores"]) == 1
    assert data1["scores"][0]["score"] == 90

    response2 = await client.get("/api/scores/222222222")
    assert response2.status_code == 200
    data2 = response2.json()
    assert len(data2["scores"]) == 1
    assert data2["scores"][0]["score"] == 85


@pytest.mark.asyncio
async def test_subjects_endpoint(client: AsyncClient) -> None:
    """Тест что эндпоинт предметов возвращает корректный список."""
    response = await client.get("/api/subjects/")
    assert response.status_code == 200
    subjects = response.json()

    assert isinstance(subjects, list)
    assert len(subjects) > 0

    required_subjects = ["Математика", "Русский язык", "Физика"]
    for subject in required_subjects:
        assert subject in subjects
