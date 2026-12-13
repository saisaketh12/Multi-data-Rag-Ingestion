from fastapi import APIRouter

from backend.models.retrieval_models import RetrievalRequest
from backend.services.retrieval_service import RetrievalService

router = APIRouter(
    prefix="/retrieve",
    tags=["Retrieval"]
)


@router.post("")
def retrieve(request: RetrievalRequest):
    return RetrievalService.retrieve(request)