from backend.models.retrieval_models import RetrievalRequest
from backend.retrieval.filter_builder import build_filters
from backend.retrieval.retrieval_pipeline import run_retrieval_pipeline


class RetrievalService:

    @staticmethod
    def retrieve(request: RetrievalRequest):

        filters = build_filters(
            document_type=request.document_type,
            source=request.source,
            programming_language=request.programming_language,
        )

        result = run_retrieval_pipeline(
            query=request.query,
            embedding_model=request.embedding_model,
            top_k=request.top_k,
            filters=filters,
        )

        return {
            "retrieved_chunks": [
                {
                    "content": chunk.document.page_content,
                    "metadata": chunk.document.metadata,
                    "similarity_score": chunk.similarity_score,
                    "distance": chunk.distance,
                }
                for chunk in result.retrieved_chunks
            ],
            "statistics": {
                "query": result.statistics.query,
                "embedding_model": result.statistics.embedding_model,
                "collection_name": result.statistics.collection_name,
                "top_k_requested": result.statistics.top_k_requested,
                "chunks_retrieved": result.statistics.chunks_retrieved,
                "highest_similarity": result.statistics.highest_similarity,
                "lowest_similarity": result.statistics.lowest_similarity,
                "average_similarity": result.statistics.average_similarity,
                "retrieval_time_ms": result.statistics.retrieval_time_ms,
            }
        }