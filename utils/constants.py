"""
Project-wide constants.

This file contains all metadata keys used across the ingestion pipeline.
Using constants avoids typos and keeps metadata consistent.
"""

# ==========================
# Document Metadata
# ==========================

DOCUMENT_ID = "document_id"
SOURCE = "source"
DOCUMENT_TYPE = "document_type"

# ==========================
# PDF Metadata
# ==========================

PAGE = "page"

# ==========================
# CSV Metadata
# ==========================

ROW = "row"

# ==========================
# JSON Metadata
# ==========================

JSON_PATH = "json_path"

# ==========================
# Markdown Metadata
# ==========================

HEADING = "heading"

# ==========================
# Code Metadata
# ==========================

CLASS_NAME = "class_name"
FUNCTION_NAME = "function_name"

# ==========================
# OCR Metadata
# ==========================

OCR_ENGINE = "ocr_engine"
OCR_CONFIDENCE = "ocr_confidence"

# ==========================
# Chunk Metadata
# ==========================

CHUNK_ID = "chunk_id"
CHUNK_NUMBER = "chunk_number"
TOTAL_CHUNKS = "total_chunks"
CHUNKING_STRATEGY = "chunking_strategy"
CHUNK_SIZE = "chunk_size"
CHUNK_OVERLAP = "chunk_overlap"

# ==========================
# Embedding Metadata
# ==========================

EMBEDDING_MODEL = "embedding_model"
EMBEDDING_DIMENSION = "embedding_dimension"

# ==========================
# General Metadata
# ==========================

INGESTION_TIME = "ingestion_time"
VERSION = "version"

# ======================================
# Chunk Metadata
# ======================================

PARENT_DOCUMENT_ID = "parent_document_id"

CHUNK_ID = "chunk_id"

CHUNK_NUMBER = "chunk_number"

TOTAL_CHUNKS = "total_chunks"

CHUNKING_STRATEGY = "chunking_strategy"

CHUNK_SIZE = "chunk_size"

CHUNK_OVERLAP = "chunk_overlap"

# ======================================
# Chunking Strategies
# ======================================

RECURSIVE = "recursive"

MARKDOWN = "markdown"

PRE_CHUNKED = "pre_chunked"

CODE = "code"

# ======================================
# Excel Metadata
# ======================================

SHEET_NAME = "sheet_name"

ROW_NUMBER = "row_number"

TOTAL_ROWS = "total_rows"

TOTAL_COLUMNS = "total_columns"

COLUMNS = "columns"

# ======================================
# File Type Groups
# ======================================

SHOW_CHUNKING_OPTIONS = {

    ".pdf",

    ".docx",

    ".txt",

    ".md",

    ".png",

    ".jpg",

    ".jpeg",

}


CODE_EXTENSIONS = {

    ".py",

    ".java",

    ".js",

    ".ts",

    ".cpp",

    ".c",

    ".cs",

    ".go",

    ".php",

    ".rb",

    ".rs",

    ".kt",

    ".swift",

    ".sql",

    ".html",

    ".css",

}