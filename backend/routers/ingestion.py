from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Form

from backend.services.ingestion_service import IngestionService

router = APIRouter(
    prefix="/ingest",
    tags=["Ingestion"],
)


@router.post("")
def ingest(
    file: UploadFile = File(...),

    embedding_model: str = Form(...),

    chunk_size: int | None = Form(None),

    chunk_overlap: int | None = Form(None),
):

    return IngestionService.ingest(
        file=file,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        embedding_model=embedding_model,
    )