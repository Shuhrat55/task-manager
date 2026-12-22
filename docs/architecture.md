# Архитектура

- FastAPI (api.py) → бизнес-логика (crud.py) → ORM (models.py) → PostgreSQL (db.py)
- Авторизация: security.py, X-Api-Key
- UI: ui.py + Jinja2-шаблоны
- Миграции: Alembic
- Контейнеризация: Docker Compose (backend + db)