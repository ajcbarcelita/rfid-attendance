# backend

API, reader authentication, tap storage and schedule matching. Django with Django Ninja on PostgreSQL 18; FastAPI is the fallback (see `docs/DECISIONS.md`).

Secrets go in a gitignored `.env`; commit only `.env.example`.

```bash
uv sync                              # create .venv and install dependencies
cp .env.example .env                 # then fill in the secret key and database password
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver    # API at /api/ (docs at /api/docs), admin at /admin/
uv run pytest
uv run ruff check .
```
