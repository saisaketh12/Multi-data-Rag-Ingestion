"""
Sentence Transformer Embedder

Generates embeddings for LangChain Documents.
"""

from sentence_transformers import SentenceTransformer

import streamlit as st


@st.cache_resource
def load_model(model_name):
    """
    Load and cache the embedding model.
    """

    return SentenceTransformer(model_name)


def generate_embeddings(
    documents,
    model_name,
):
    """
    Generate embeddings for LangChain Documents.

    Parameters
    ----------
    documents : list[Document]

    model_name : str

    Returns
    -------
    list[list[float]]
    """

    model = load_model(model_name)

    texts = [
        document.page_content
        for document in documents
    ]

    embeddings = model.encode(
        texts,
        show_progress_bar=True
    )

    return embeddings


def get_embedding_dimension(
    model_name,
):
    """
    Returns embedding dimension.
    """

    model = load_model(
        model_name
    )

    return model.get_embedding_dimension()