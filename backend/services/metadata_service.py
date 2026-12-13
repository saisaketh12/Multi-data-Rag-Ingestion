from backend.config import SUPPORTED_EMBEDDING_MODELS
from backend.config import DEFAULT_EMBEDDING_MODEL

from backend.vectordb.chroma_manager import (
    get_available_document_types,
    get_available_sources,
    get_available_languages,
)


class MetadataService:

    @staticmethod
    def get_embedding_models():
        return SUPPORTED_EMBEDDING_MODELS

    @staticmethod
    def get_document_types(
    embedding_model,):
        return get_available_document_types(
        embedding_model
    )

    @staticmethod
    def get_sources(
    embedding_model,):
        return get_available_sources(
        embedding_model
    )

    @staticmethod
    def get_languages(
    embedding_model,):
        return get_available_languages(
        embedding_model
    )