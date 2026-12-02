from fastapi import FastAPI

from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    description="Backend API for uploading PDFs and asking questions using RAG (PostgreSQL + pgvector + OpenAI).",
    version="0.1.0",
)


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    """Basic health check endpoint for monitoring and container readiness."""
    return {
        "status": "ok",
        "app": settings.app_name,
        "environment": settings.environment,
    }
