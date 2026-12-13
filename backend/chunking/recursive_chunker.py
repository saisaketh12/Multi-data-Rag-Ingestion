"""
Recursive Chunker

Used for:
- PDF
- DOCX
- TXT
- Images (OCR output)
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter

from backend.chunking.chunk_metadata_enricher import enrich_chunk_metadata
from utils.constants import RECURSIVE
from backend.config import (
    DEFAULT_CHUNK_SIZE,
    DEFAULT_CHUNK_OVERLAP,
)



def chunk_documents(
    documents,
    chunk_size,
    chunk_overlap,
):
    """
    Splits documents using RecursiveCharacterTextSplitter.

    Parameters
    ----------
    documents : list[Document]

    chunk_size : int

    chunk_overlap : int

    Returns
    -------
    list[Document]
    """
    chunk_size = chunk_size or DEFAULT_CHUNK_SIZE
    chunk_overlap = chunk_overlap or DEFAULT_CHUNK_OVERLAP

    splitter = RecursiveCharacterTextSplitter(
    chunk_size=chunk_size,
    chunk_overlap=chunk_overlap,
)
    

    all_chunks = []

    for document in documents:

        chunks = splitter.split_documents([document])

        chunks = enrich_chunk_metadata(
            chunks=chunks,
            parent_metadata=document.metadata,
            chunking_strategy=RECURSIVE,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

        all_chunks.extend(chunks)

    return all_chunks