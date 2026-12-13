from fastapi import FastAPI

from backend.routers.health import router as health_router
from backend.routers.metadata import router as metadata_router
from backend.routers.retrieval import router as retrieval_router
from backend.routers.ingestion import (
    router as ingestion_router
)

app = FastAPI(
    title="RAG Ingestion API",
    version="1.0.0",
)

app.include_router(health_router)
app.include_router(metadata_router)
app.include_router(retrieval_router)
app.include_router(ingestion_router)