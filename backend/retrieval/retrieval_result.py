"""
Retrieval Result Models
"""

from dataclasses import dataclass

from langchain_core.documents import Document


# ======================================
# Retrieved Chunk
# ======================================

@dataclass
class RetrievedChunk:

    document: Document

    distance: float

    similarity_score: float


# ======================================
# Retrieval Statistics
# ======================================

from dataclasses import dataclass


@dataclass
class RetrievalStatistics:

    query: str

    embedding_model: str

    collection_name: str

    top_k_requested: int

    chunks_retrieved: int

    highest_similarity: float

    lowest_similarity: float

    average_similarity: float

    retrieval_time_ms: float

# ======================================
# Retrieval Result
# ======================================

@dataclass
class RetrievalResult:
    """
    Complete retrieval response.
    """

    retrieved_chunks: list[RetrievedChunk]

    statistics: RetrievalStatistics