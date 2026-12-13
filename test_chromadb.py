from pathlib import Path

from ingestion.loader_factory import load_document
from chunking.chunk_factory import chunk_documents
from embedding.embedder import generate_embeddings

from vectordb.chroma_manager import (
    store_documents,
    get_collection_statistics,
)

MODEL = "all-MiniLM-L6-v2"

file_path = Path("uploaded_files") / "mliq.pdf"

documents = load_document(file_path)

chunks = chunk_documents(
    documents,
    chunk_size=500,
    chunk_overlap=100,
)

embeddings = generate_embeddings(
    documents=chunks,
    model_name=MODEL,
)

store_documents(
    chunks,
    embeddings,
)

print()

print(
    get_collection_statistics()
)