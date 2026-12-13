"""
Global configuration for the RAG Ingestion Studio.
"""

from pathlib import Path

# ======================================
# Project Directories
# ======================================

BASE_DIR = Path(__file__).resolve().parent

UPLOAD_DIR = BASE_DIR / "uploaded_files"

# ======================================
# Chunking
# ======================================

DEFAULT_CHUNK_SIZE = 500

DEFAULT_CHUNK_OVERLAP = 100

# ======================================
# Embedding
# ======================================

# ======================================
# Embedding Models
# ======================================

SUPPORTED_EMBEDDING_MODELS = [

    "all-MiniLM-L6-v2",

    "all-mpnet-base-v2",

    "BAAI/bge-small-en-v1.5",

]

DEFAULT_EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# ======================================
# Vector Database
# ======================================

CHROMA_COLLECTION_NAME = "rag_ingestion"

CHROMA_DB_PATH = BASE_DIR / "vectordb" / "chroma_db"

# ======================================
# Supported File Types
# ======================================

SUPPORTED_FILE_TYPES = [
    "pdf",
    "docx",
    "txt",
    "md",
    "csv",
    "json",
    "xlsx",
    "xls",
    "png",
    "jpg",
    "jpeg",
    "py",
]

# ======================================
# ChromaDB Configuration
# ======================================

CHROMA_DB_PATH = (
    BASE_DIR /
    "vectordb" /
    "chroma_db"
)

CHROMA_COLLECTION_NAME = (
    "rag_ingestion"
)

CHROMA_DISTANCE_METRIC = "cosine"