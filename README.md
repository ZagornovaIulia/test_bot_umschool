# ЕГЭ Баллы - Telegram Бот + API

Приложение для сбора баллов ЕГЭ учеников через Telegram-бот с REST API.

## Стек

- **API**: FastAPI, SQLAlchemy, PostgreSQL
- **Бот**: aiogram 3.x
- **Деплой**: Docker, docker-compose

## Быстрый старт

1. Создайте `.env` файл:

```env
# Database
POSTGRES_USER=ege_user
POSTGRES_PASSWORD=ege_password
POSTGRES_DB=ege_database
DATABASE_URL=postgresql+asyncpg://ege_user:ege_password@db:5432/ege_database

# API
API_HOST=0.0.0.0
API_PORT=8000
API_BASE_URL=http://api:8000

# Telegram Bot
TELEGRAM_BOT_TOKEN=your_bot_token_here

# Logging
LOG_LEVEL=INFO
```

2. Запустите:

```bash
docker-compose up -d
```

3. Откройте Swagger UI: http://localhost:8000/docs

## Команды бота

- `/start` - Начало работы
- `/register` - Регистрация
- `/enter_scores` - Ввод баллов
- `/view_scores` - Просмотр баллов

## API

- `POST /api/students/` - Создать ученика
- `GET /api/students/{telegram_id}` - Получить ученика
- `POST /api/scores/` - Добавить/обновить баллы
- `GET /api/scores/{telegram_id}` - Получить баллы
- `GET /api/subjects/` - Список предметов

## Структура

```
api/
  app/
    endpoints/      # API endpoints
    services/       # Бизнес-логика
    db/            # База данных
    schemas/       # Pydantic схемы
    core/          # Настройки
  alembic/         # Миграции

bot/
  app/
    handlers/      # Обработчики команд
    keyboards/     # Клавиатуры
    services/      # API клиент
    states/        # FSM
```

## Разработка

Применить миграции:

```bash
cd api && alembic upgrade head
```

Запустить тесты:

```bash
docker-compose run --rm api pytest
```

Очистить и пересобрать:

```bash
docker-compose down -v
docker-compose up -d --build
```
