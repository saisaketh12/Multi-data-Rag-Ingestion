"""
Loader Factory

Selects the appropriate loader based on the file extension.
"""

from pathlib import Path
import importlib

LOADER_MAPPING = {
    ".pdf": "backend.ingestion.pdf_loader",
    ".docx": "backend.ingestion.docx_loader",
    ".txt": "backend.ingestion.txt_loader",
    ".md": "backend.ingestion.markdown_loader",
    ".csv": "backend.ingestion.csv_loader",
    ".json": "backend.ingestion.json_loader",
    ".png": "backend.ingestion.image_loader",
    ".jpg": "backend.ingestion.image_loader",
    ".jpeg": "backend.ingestion.image_loader",
    ".py": "backend.ingestion.code_loader",
    ".java": "backend.ingestion.code_loader",
    ".js": "backend.ingestion.code_loader",
    ".ts": "backend.ingestion.code_loader",
    ".cpp": "backend.ingestion.code_loader",
    ".c": "backend.ingestion.code_loader",
    ".cs": "backend.ingestion.code_loader",
    ".go": "backend.ingestion.code_loader",
    ".php": "backend.ingestion.code_loader",
    ".rb": "backend.ingestion.code_loader",
    ".rs": "backend.ingestion.code_loader",
    ".kt": "backend.ingestion.code_loader",
    ".swift": "backend.ingestion.code_loader",
    ".sql": "backend.ingestion.code_loader",
    ".html": "backend.ingestion.code_loader",
    ".css": "backend.ingestion.code_loader",
    ".xlsx": "backend.ingestion.excel_loader",
    ".xls": "backend.ingestion.excel_loader",
}


def load_document(file_path):

    extension = Path(file_path).suffix.lower()

    module_name = LOADER_MAPPING.get(extension)

    if module_name is None:
        raise ValueError(f"Unsupported file type: {extension}")

    module = importlib.import_module(module_name)

    return module.load(file_path)