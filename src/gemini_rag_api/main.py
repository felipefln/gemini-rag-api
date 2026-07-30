from fastapi import FastAPI

from gemini_rag_api.core.config import settings
from gemini_rag_api.routers.health import router as health_router
from gemini_rag_api.routers.ingestion import router as ingestion_router
from gemini_rag_api.routers.query import router as query_router


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name, version="0.1.0")
    app.include_router(health_router)
    app.include_router(ingestion_router)
    app.include_router(query_router)
    return app


app = create_app()


def main() -> None:
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
