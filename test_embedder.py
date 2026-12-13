"""
Test Sentence Transformer Embedder
"""

from pathlib import Path

from ingestion.loader_factory import load_document
from chunking.chunk_factory import chunk_documents

from embedding.embedder import (
    generate_embeddings,
    get_embedding_dimension,
)


MODEL_NAME = "all-MiniLM-L6-v2"

file_path = Path("uploaded_files") / "mliq.pdf"

documents = load_document(file_path)

chunks = chunk_documents(
    documents=documents,
    chunk_size=500,
    chunk_overlap=100,
)

embeddings = generate_embeddings(
    documents=chunks,
    model_name=MODEL_NAME,
)

print()

print(f"Embedding Model : {MODEL_NAME}")

print(f"Embedding Dimension : {get_embedding_dimension(MODEL_NAME)}")

print(f"Number of Chunks : {len(chunks)}")

print(f"Number of Embeddings : {len(embeddings)}")

print()

print("First Embedding")

print("-" * 50)

print(embeddings[0][:10])