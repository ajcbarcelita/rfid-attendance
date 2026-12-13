# backend

API, reader authentication, tap storage and schedule matching. Django with Django Ninja on PostgreSQL 18; FastAPI is the fallback (see `docs/DECISIONS.md`).

Secrets go in a gitignored `.env`; commit only `.env.example`.
