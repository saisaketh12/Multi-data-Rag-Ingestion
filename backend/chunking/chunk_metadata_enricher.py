"""
Adds chunk-specific metadata to LangChain Document objects.
"""

from copy import deepcopy

from utils.constants import (
    DOCUMENT_ID,
    PARENT_DOCUMENT_ID,
    CHUNK_ID,
    CHUNK_NUMBER,
    TOTAL_CHUNKS,
    CHUNKING_STRATEGY,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
)


def enrich_chunk_metadata(
    chunks,
    parent_metadata,
    chunking_strategy,
    chunk_size,
    chunk_overlap,
):
    """
    Adds chunk metadata while preserving the original metadata.

    Parameters
    ----------
    chunks : list[Document]

    parent_metadata : dict

    chunking_strategy : str

    chunk_size : int

    chunk_overlap : int

    Returns
    -------
    list[Document]
    """

    total_chunks = len(chunks)

    parent_document_id = parent_metadata[DOCUMENT_ID]

    for index, chunk in enumerate(chunks, start=1):

        metadata = deepcopy(parent_metadata)

        # Remove document_id since this Document now represents a chunk
        metadata.pop(DOCUMENT_ID, None)

        # Add chunk metadata
        metadata[PARENT_DOCUMENT_ID] = parent_document_id

        metadata[CHUNK_ID] = (
            f"{parent_document_id}_chunk_{index}"
        )

        metadata[CHUNK_NUMBER] = index

        metadata[TOTAL_CHUNKS] = total_chunks

        metadata[CHUNKING_STRATEGY] = chunking_strategy

        metadata[CHUNK_SIZE] = chunk_size

        metadata[CHUNK_OVERLAP] = chunk_overlap

        chunk.metadata = metadata

    return chunks