"""
Pre-Chunked Chunker

Used for:
- CSV
- JSON
- Excel
"""

from backend.chunking.chunk_metadata_enricher import enrich_chunk_metadata
from utils.constants import PRE_CHUNKED


def chunk_documents(
    documents,
    chunk_size,
    chunk_overlap,
):
    """
    Returns documents without additional splitting.

    Used for document types that are already
    logically chunked (row/object based).
    """

    all_chunks = []

    for document in documents:

        chunks = [document]

        chunks = enrich_chunk_metadata(
            chunks=chunks,
            parent_metadata=document.metadata,
            chunking_strategy=PRE_CHUNKED,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

        all_chunks.extend(chunks)

    return all_chunks