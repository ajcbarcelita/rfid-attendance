# backend

API, reader authentication, tap storage and schedule matching. FastAPI, SQLAlchemy 2 and Alembic on PostgreSQL 18 (see `docs/DECISIONS.md`).

Secrets go in a gitignored `.env`; commit only `.env.example`.

```bash
uv sync                                  # create .venv and install dependencies
cp .env.example .env                     # then set DATABASE_URL
uv run fastapi dev app/main.py           # http://127.0.0.1:8000/api/docs
uv run alembic revision --autogenerate -m "add rooms"   # after adding or changing models
uv run alembic upgrade head              # apply migrations
uv run pytest
uv run ruff check .
```

Layout: `app/main.py` (app and routers), `app/config.py` (settings from `.env`), `app/db.py` (engine, `Base`, per-request session), `app/routers/` (endpoints), `alembic/` (migrations).
