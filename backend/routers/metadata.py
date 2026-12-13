from fastapi import APIRouter

from backend.services.metadata_service import MetadataService

router = APIRouter(
    prefix="/metadata",
    tags=["Metadata"],
)


@router.get("/embedding-models")
def get_embedding_models():
    return {
        "embedding_models": MetadataService.get_embedding_models()
    }


@router.get("/document-types")
def get_document_types(
    embedding_model: str,
):
    return {
        "document_types":
        MetadataService.get_document_types(
            embedding_model
        )
    }


@router.get("/sources")
def get_sources(
    embedding_model: str,
):
    return {
        "sources":
        MetadataService.get_sources(
            embedding_model
        )
    }


@router.get("/languages")
def get_languages(
    embedding_model: str,
):
    return {
        "languages":
        MetadataService.get_languages(
            embedding_model
        )
    }