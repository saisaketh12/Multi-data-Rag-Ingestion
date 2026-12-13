"""
ChromaDB Manager

Handles storing and retrieving document embeddings.
"""

import chromadb

from backend.config import (
    CHROMA_DB_PATH,
    CHROMA_COLLECTION_NAME,
)

from backend.config import CHROMA_DISTANCE_METRIC


_client = None


def get_client():
    """
    Returns a singleton PersistentClient.
    """

    global _client

    if _client is None:

        _client = chromadb.PersistentClient(
            path=str(CHROMA_DB_PATH)
        )

    return _client


def get_collection_name(
    embedding_model,
):
    """
    Creates a unique collection name
    for each embedding model.
    """

    model = (
        embedding_model
        .replace("/", "_")
        .replace("-", "_")
        .replace(".", "_")
        .lower()
    )

    return f"{CHROMA_COLLECTION_NAME}_{model}"


def get_collection(
    embedding_model,
):
    """
    Returns the collection corresponding
    to the selected embedding model.
    """

    client = get_client()

    collection_name = get_collection_name(
        embedding_model
    )

    return client.get_or_create_collection(

    name=collection_name,

    metadata={
        "hnsw:space": CHROMA_DISTANCE_METRIC
    }

)


def store_documents(
    chunks,
    embeddings,
    embedding_model,
):
    """
    Store chunks inside ChromaDB.
    """

    collection = get_collection(
        embedding_model
    )

    ids = []
    documents = []
    metadatas = []
    vectors = []

    for chunk, embedding in zip(
        chunks,
        embeddings,
    ):

        ids.append(
            chunk.metadata["chunk_id"]
        )

        documents.append(
            chunk.page_content
        )

        metadatas.append(
            chunk.metadata
        )

        vectors.append(
            embedding.tolist()
        )

    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=vectors,
    )


def similarity_search(
    query_embedding,
    embedding_model,
    top_k=5,
    filters=None,
):
    """
    Performs semantic similarity search.
    """

    collection = get_collection(
        embedding_model
    )

    kwargs = {

        "query_embeddings": [
            query_embedding
        ],

        "n_results": top_k,

        "include": [
            "documents",
            "metadatas",
            "distances",
        ],

    }

    if filters is not None:

        kwargs["where"] = filters

    return collection.query(
        **kwargs
    )


def get_collection_statistics(
    embedding_model,
):
    """
    Returns collection statistics.
    """

    collection = get_collection(
        embedding_model
    )

    return {

        "collection_name": collection.name,

        "vector_count": collection.count(),

    }


def delete_collection(
    embedding_model,
):
    """
    Deletes a collection.
    """

    client = get_client()

    client.delete_collection(
        get_collection_name(
            embedding_model
        )
    )

def get_collection_name(
    embedding_model,
):
    """
    Returns the ChromaDB collection name
    for the selected embedding model.
    """

    return (
        embedding_model
        .replace("/", "_")
        .replace("-", "_")
    )

def get_available_document_types(
    embedding_model,
):
    """
    Returns all available document types
    in the collection.
    """

    collection = get_collection(
        embedding_model
    )

    results = collection.get(
        include=["metadatas"]
    )

    document_types = {

        metadata.get(
            "document_type"
        )

        for metadata in results["metadatas"]

        if metadata.get(
            "document_type"
        )

    }

    return sorted(
        document_types
    )

def get_available_sources(
    embedding_model,
):
    """
    Returns all source documents
    stored in the collection.
    """

    collection = get_collection(
        embedding_model
    )

    results = collection.get(
        include=["metadatas"]
    )

    sources = {

        metadata.get(
            "source"
        )

        for metadata in results["metadatas"]

        if metadata.get(
            "source"
        )

    }

    return sorted(
        sources
    )

def get_available_languages(
    embedding_model,
):
    """
    Returns all programming languages
    stored in the collection.
    """

    collection = get_collection(
        embedding_model
    )

    results = collection.get(
        include=["metadatas"]
    )

    languages = {

        metadata.get(
            "programming_language"
        )

        for metadata in results["metadatas"]

        if metadata.get(
            "programming_language"
        )

    }

    return sorted(
        languages
    )
