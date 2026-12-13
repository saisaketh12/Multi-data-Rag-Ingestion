"""
Retrieval Pipeline
"""

import time
from statistics import mean

from backend.config import (
    CHROMA_DISTANCE_METRIC,
)

from backend.retrieval.retriever import (
    retrieve,
)

from backend.retrieval.retrieval_result import (
    RetrievalResult,
    RetrievalStatistics,
)

from backend.vectordb.chroma_manager import (
    get_collection_name,
)


def run_retrieval_pipeline(
    query,
    embedding_model,
    top_k=5,
    filters=None,
):
    """
    Executes the semantic retrieval pipeline.

    Parameters
    ----------
    query : str
        User query.

    embedding_model : str
        Embedding model used for retrieval.

    top_k : int
        Number of chunks to retrieve.

    filters : dict | None
        Optional metadata filters.

    Returns
    -------
    RetrievalResult
    """

    # ---------------------------------
    # Retrieve Chunks
    # ---------------------------------

    start_time = time.perf_counter()

    retrieved_chunks = retrieve(
        query=query,
        embedding_model=embedding_model,
        top_k=top_k,
        filters=filters,
    )

    retrieval_time_ms = (
        time.perf_counter() - start_time
    ) * 1000

    # ---------------------------------
    # Calculate Similarity Scores
    # ---------------------------------

    similarity_scores = []

    for chunk in retrieved_chunks:

        if CHROMA_DISTANCE_METRIC == "cosine":

            similarity = 1 - chunk.distance

        else:
            # Future support for L2/IP metrics
            similarity = chunk.distance

        similarity = round(similarity, 4)

        chunk.similarity_score = similarity

        similarity_scores.append(similarity)

    # ---------------------------------
    # Retrieval Statistics
    # ---------------------------------

    statistics = RetrievalStatistics(

        query=query,

        embedding_model=embedding_model,

        collection_name=get_collection_name(
            embedding_model
        ),

        top_k_requested=top_k,

        chunks_retrieved=len(
            retrieved_chunks
        ),

        highest_similarity=max(
            similarity_scores,
            default=0,
        ),

        lowest_similarity=min(
            similarity_scores,
            default=0,
        ),

        average_similarity=round(
            mean(similarity_scores),
            4,
        ) if similarity_scores else 0,

        retrieval_time_ms=round(
            retrieval_time_ms,
            2,
        ),
    )

    # ---------------------------------
    # Return Result
    # ---------------------------------

    return RetrievalResult(

        retrieved_chunks=retrieved_chunks,

        statistics=statistics,

    )