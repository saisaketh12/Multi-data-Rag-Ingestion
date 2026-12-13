"""
Markdown Chunker
"""

from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter

from backend.chunking.chunk_metadata_enricher import enrich_chunk_metadata
from utils.constants import MARKDOWN


def chunk_documents(
    documents,
    chunk_size,
    chunk_overlap,
):
    """
    Split Markdown documents based on headings.
    """

    headers_to_split_on = [
        ("#", "Header 1"),
        ("##", "Header 2"),
        ("###", "Header 3"),
    ]

    splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=headers_to_split_on
    )

    all_chunks = []

    for document in documents:

        chunks = splitter.split_text(document.page_content)

        markdown_chunks = []

        for chunk in chunks:

            markdown_chunks.append(
                Document(
                    page_content=chunk.page_content,
                    metadata=document.metadata.copy()
                )
            )

        markdown_chunks = enrich_chunk_metadata(
            chunks=markdown_chunks,
            parent_metadata=document.metadata,
            chunking_strategy=MARKDOWN,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

        all_chunks.extend(markdown_chunks)

    return all_chunks