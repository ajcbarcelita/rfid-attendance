from fastapi import FastAPI

from app.config import settings
from app.routers import health

# Everything lives under /api so the Vite dev proxy (and later one reverse proxy) can route it.
app = FastAPI(
    title="Attendance API",
    debug=settings.debug,
    docs_url="/api/docs",
    openapi_url="/api/openapi.json",
    redoc_url=None,
)

app.include_router(health.router, prefix="/api")
