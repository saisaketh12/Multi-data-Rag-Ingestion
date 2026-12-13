"""
Retriever

Performs semantic similarity search using ChromaDB.
"""

from langchain_core.documents import Document

from backend.embedding.embedder import (
    load_model,
)

from backend.retrieval.retrieval_result import (
    RetrievedChunk,
)

from backend.vectordb.chroma_manager import (
    similarity_search,
)


def retrieve(
    query,
    embedding_model,
    top_k=5,
    filters=None,
):
    """
    Retrieves the most relevant chunks.

    Parameters
    ----------
    query : str

    embedding_model : str

    top_k : int

    filters : dict | None

    Returns
    -------
    list[RetrievedChunk]
    """

    # -----------------------------------------
    # Generate Query Embedding
    # -----------------------------------------

    model = load_model(
        embedding_model
    )

    query_embedding = model.encode(
        query
    ).tolist()

    # -----------------------------------------
    # Similarity Search
    # -----------------------------------------

    results = similarity_search(

        query_embedding=query_embedding,

        embedding_model=embedding_model,

        top_k=top_k,

        filters=filters,

    )

    retrieved_chunks = []

    # -----------------------------------------
    # Convert Results
    # -----------------------------------------

    documents = results.get(
        "documents",
        [[]],
    )[0]

    metadatas = results.get(
        "metadatas",
        [[]],
    )[0]

    distances = results.get(
        "distances",
        [[]],
    )[0]

    for document, metadata, distance in zip(

        documents,

        metadatas,

        distances,

    ):

        retrieved_chunks.append(

            RetrievedChunk(

    document=Document(

        page_content=document,

        metadata=metadata,

    ),

    distance=distance,

    similarity_score=0.0,

)

        )

    return retrieved_chunks