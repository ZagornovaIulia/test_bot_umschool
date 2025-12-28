.PHONY: help build up down restart logs test format lint clean migration migrate

help:
	@echo "Available commands:"
	@echo "  make build      - Build Docker containers"
	@echo "  make up         - Start all services"
	@echo "  make down       - Stop all services"
	@echo "  make restart    - Restart all services"
	@echo "  make logs       - View logs"
	@echo "  make test       - Run tests"
	@echo "  make format     - Format code with black"
	@echo "  make lint       - Lint code"
	@echo "  make clean      - Clean up containers and volumes"
	@echo "  make migration  - Create new migration"
	@echo "  make migrate    - Run migrations"

build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

restart:
	docker-compose restart

logs:
	docker-compose logs -f

logs-api:
	docker-compose logs -f api

logs-bot:
	docker-compose logs -f bot

logs-db:
	docker-compose logs -f db

test:
	pytest

test-cov:
	pytest --cov=app --cov-report=html

format:
	black api/ bot/
	isort api/ bot/

lint:
	flake8 api/ bot/
	mypy api/ bot/

clean:
	docker-compose down -v
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage

migration:
	cd api && alembic revision --autogenerate -m "$(name)"

migrate:
	cd api && alembic upgrade head

db-shell:
	docker-compose exec db psql -U ege_user -d ege_database

api-shell:
	docker-compose exec api sh

bot-shell:
	docker-compose exec bot sh
