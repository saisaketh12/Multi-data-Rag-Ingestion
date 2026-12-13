"""
Ingestion Pipeline

Orchestrates the complete ingestion workflow.
"""

from backend.ingestion.loader_factory import load_document

from backend.chunking.chunk_factory import chunk_documents

from backend.embedding.embedder import (
    generate_embeddings,
    get_embedding_dimension,
)

from backend.vectordb.chroma_manager import (
    store_documents,
    get_collection_statistics,
)

from backend.pipeline.pipeline_result import (
    PipelineResult,
    PipelineStatistics,
)


def run_pipeline(
    file_path,
    chunk_size,
    chunk_overlap,
    embedding_model,
):
    """
    Executes the complete ingestion pipeline.
    """

    # ---------------------------------
    # Load
    # ---------------------------------

    documents = load_document(file_path)

    # ---------------------------------
    # Chunk
    # ---------------------------------

    chunks = chunk_documents(
        documents=documents,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    # ---------------------------------
    # Embeddings
    # ---------------------------------

    embeddings = generate_embeddings(
        documents=chunks,
        model_name=embedding_model,
    )

    embedding_dimension = (
        get_embedding_dimension(
            embedding_model
        )
    )

    # ---------------------------------
    # Store in ChromaDB
    # ---------------------------------

    store_documents(
        chunks=chunks,
        embeddings=embeddings,
        embedding_model=embedding_model,
    )

    collection_statistics = (
        get_collection_statistics(
            embedding_model
        )
    )

    # ---------------------------------
    # Statistics
    # ---------------------------------

    statistics = PipelineStatistics(

        document_count=len(documents),

        chunk_count=len(chunks),

        embedding_count=len(embeddings),

        embedding_dimension=embedding_dimension,

        vector_count=collection_statistics[
            "vector_count"
        ],

        collection_name=collection_statistics[
            "collection_name"
        ],

    )

    return PipelineResult(

        documents=documents,

        chunks=chunks,

        embeddings=embeddings,

        statistics=statistics,

    )