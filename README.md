# Сервис управления задачами команды

MVP-сервис для ведения проектов и задач, назначения исполнителей,
контроля статусов и сроков, канбан-доска.

## Запуск

```bash
cp .env.example .env
docker compose up --build
Открыть:

Swagger UI: http://localhost:8080/docs

Веб-панель: http://localhost:8080/ui

Health: http://localhost:8080/health

Стек
FastAPI, PostgreSQL 16, SQLAlchemy 2.0, Alembic, Docker Compose, Jinja2.