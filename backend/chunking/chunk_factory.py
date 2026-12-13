"""
Chunk Factory

Selects the appropriate chunking strategy
based on the document type.
"""

import importlib

from utils.constants import DOCUMENT_TYPE


CHUNKER_MAPPING = {

    "pdf": "backend.chunking.recursive_chunker",

    "docx": "backend.chunking.recursive_chunker",

    "txt": "backend.chunking.recursive_chunker",

    "image": "backend.chunking.recursive_chunker",

    "markdown": "backend.chunking.markdown_chunker",

    "csv": "backend.chunking.pre_chunked_chunker",

    "json": "backend.chunking.pre_chunked_chunker",

    "excel": "backend.chunking.pre_chunked_chunker",

    "code": "backend.chunking.code_chunker",
}


def chunk_documents(
    documents,
    chunk_size=None,
    chunk_overlap=None,
):
    """
    Chunks documents based on the document type.
    """

    if not documents:
        return []

    document_type = documents[0].metadata[DOCUMENT_TYPE]

    module_name = CHUNKER_MAPPING.get(
        document_type
    )

    if module_name is None:

        raise ValueError(
            f"No chunker available for '{document_type}'"
        )

    module = importlib.import_module(
        module_name
    )

    return module.chunk_documents(
        documents=documents,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )