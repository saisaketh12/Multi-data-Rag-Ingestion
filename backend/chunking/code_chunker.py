"""
Code Chunker

Uses LlamaIndex CodeSplitter to create
syntax-aware chunks for source code.
"""

from langchain_core.documents import (
    Document as LangChainDocument,
)

from llama_index.core import (
    Document as LlamaDocument,
)

from llama_index.core.node_parser import (
    CodeSplitter,
)

from backend.chunking.chunk_metadata_enricher import (
    enrich_chunk_metadata,
)

from utils.constants import CODE


def chunk_documents(
    documents,
    chunk_size=None,
    chunk_overlap=None,
):
    """
    Chunk source code using
    LlamaIndex CodeSplitter.

    Parameters
    ----------
    documents : list[Document]

    chunk_size : ignored

    chunk_overlap : ignored

    Returns
    -------
    list[Document]
    """

    all_chunks = []

    for document in documents:

        language = document.metadata[
            "programming_language"
        ]

        splitter = CodeSplitter(
            language=language,
        )

        llama_document = LlamaDocument(
            text=document.page_content
        )

        nodes = splitter.get_nodes_from_documents(
            [llama_document]
        )

        chunks = []

        for node in nodes:

            chunks.append(

                LangChainDocument(

                    page_content=node.text,

                    metadata={},

                )

            )

        chunks = enrich_chunk_metadata(

            chunks=chunks,

            parent_metadata=document.metadata,

            chunking_strategy=CODE,

            chunk_size=None,

            chunk_overlap=None,

        )

        all_chunks.extend(chunks)

    return all_chunks