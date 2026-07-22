from fastapi import FastAPI

from .config import get_settings
from .logging import configure_logging
from .routes import router


def create_app() -> FastAPI:
    configure_logging()
    settings = get_settings()
    api = FastAPI(title=settings.app_name, version="0.1.0")
    api.include_router(router)

    @api.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok", "service": settings.app_name}

    return api


app = create_app()
