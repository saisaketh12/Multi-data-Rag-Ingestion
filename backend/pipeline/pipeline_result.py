"""
Pipeline Result Models
"""

from dataclasses import dataclass

from langchain_core.documents import Document


@dataclass
class PipelineStatistics:
    """
    Statistics generated during the ingestion pipeline.
    """

    document_count: int

    chunk_count: int

    embedding_count: int

    embedding_dimension: int

    vector_count: int

    collection_name: str


@dataclass
class PipelineResult:
    """
    Output of the ingestion pipeline.
    """

    documents: list[Document]

    chunks: list[Document]

    embeddings: list

    statistics: PipelineStatistics