"""Тесты для работы с предметами."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_get_subjects(client: AsyncClient) -> None:
    """Тест получения списка предметов."""
    response = await client.get("/api/subjects/")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "Математика" in data
    assert "Русский язык" in data
    assert "Физика" in data
