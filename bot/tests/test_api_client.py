"""Тесты для API клиента."""

from typing import Any
from unittest.mock import AsyncMock, patch

import pytest

from app.services.api_client import APIClient


@pytest.mark.asyncio
async def test_create_student() -> None:
    """Тест создания ученика через API клиент."""
    client: APIClient = APIClient()

    mock_response: dict[str, Any] = {
        "id": 1,
        "telegram_id": 123456789,
        "first_name": "Иван",
        "last_name": "Иванов",
    }

    with patch.object(client, '_request', new_callable=AsyncMock) as mock_request:
        mock_request.return_value = mock_response

        result: dict[str, Any] = await client.create_student(123456789, "Иван", "Иванов")

        assert result == mock_response
        mock_request.assert_called_once()


@pytest.mark.asyncio
async def test_get_student() -> None:
    """Тест получения ученика через API клиент."""
    client: APIClient = APIClient()

    mock_response: dict[str, Any] = {
        "id": 1,
        "telegram_id": 123456789,
        "first_name": "Иван",
        "last_name": "Иванов",
        "scores": []
    }

    with patch.object(client, '_request', new_callable=AsyncMock) as mock_request:
        mock_request.return_value = mock_response

        result: dict[str, Any] | None = await client.get_student(123456789)

        assert result == mock_response
        mock_request.assert_called_once()


@pytest.mark.asyncio
async def test_upsert_score() -> None:
    """Тест добавления/обновления балла через API клиент."""
    client: APIClient = APIClient()

    mock_response: dict[str, Any] = {
        "id": 1,
        "student_id": 1,
        "subject": "Математика",
        "score": 95,
    }

    with patch.object(client, '_request', new_callable=AsyncMock) as mock_request:
        mock_request.return_value = mock_response

        result: dict[str, Any] = await client.upsert_score(123456789, "Математика", 95)

        assert result == mock_response
        mock_request.assert_called_once()


@pytest.mark.asyncio
async def test_get_subjects() -> None:
    """Тест получения списка предметов через API клиент."""
    client: APIClient = APIClient()

    mock_response: list[str] = ["Математика", "Русский язык", "Физика"]

    with patch.object(client, '_request', new_callable=AsyncMock) as mock_request:
        mock_request.return_value = mock_response

        result: list[str] = await client.get_subjects()

        assert result == mock_response
        assert isinstance(result, list)
        mock_request.assert_called_once()
