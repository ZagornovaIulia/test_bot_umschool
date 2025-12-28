"""API клиент для взаимодействия с бэкенд-сервисом."""

from typing import Any

import httpx

from app.config import get_settings

settings = get_settings()


class APIClient:
    """Клиент для взаимодействия с API сервисом."""

    def __init__(self) -> None:
        self.base_url: str = settings.api_base_url
        self.timeout: float = 30.0

    async def _request(
        self, method: str, endpoint: str, **kwargs: Any
    ) -> dict[str, Any] | list[Any] | None:
        url: str = f"{self.base_url}{endpoint}"

        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response: httpx.Response = await client.request(method, url, **kwargs)
            response.raise_for_status()

            if response.status_code == 204:
                return None

            return response.json()

    async def create_student(
        self, telegram_id: int, first_name: str, last_name: str
    ) -> dict[str, Any]:
        """Зарегистрировать нового ученика."""
        data: dict[str, Any] = {
            "telegram_id": telegram_id,
            "first_name": first_name,
            "last_name": last_name,
        }

        response: dict[str, Any] | list[Any] | None = await self._request(
            "POST", "/api/students/", json=data
        )
        return response  # type: ignore[return-value]

    async def get_student(self, telegram_id: int) -> dict[str, Any] | None:
        """Получить ученика по telegram ID."""
        try:
            response: dict[str, Any] | list[Any] | None = await self._request(
                "GET", f"/api/students/{telegram_id}"
            )
            return response  # type: ignore[return-value]
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return None
            raise

    async def upsert_score(
        self, telegram_id: int, subject: str, score: int
    ) -> dict[str, Any]:
        """Добавить или обновить балл."""
        data: dict[str, Any] = {"telegram_id": telegram_id, "subject": subject, "score": score}

        response: dict[str, Any] | list[Any] | None = await self._request("POST", "/api/scores/", json=data)
        return response  # type: ignore[return-value]

    async def get_scores(self, telegram_id: int) -> dict[str, Any]:
        """Получить все баллы ученика."""
        response: dict[str, Any] | list[Any] | None = await self._request(
            "GET", f"/api/scores/{telegram_id}"
        )
        return response  # type: ignore[return-value]

    async def get_subjects(self) -> list[str]:
        """Получить список доступных предметов."""
        response: dict[str, Any] | list[Any] | None = await self._request("GET", "/api/subjects/")
        return response  # type: ignore[return-value]


api_client = APIClient()
