from pathlib import Path

from langchain_community.document_loaders import TextLoader

from backend.preprocessing.metadata_enricher import enrich_metadata


LANGUAGE_MAP = {
    ".py": "python",
    ".java": "java",
    ".js": "javascript",
    ".ts": "typescript",
    ".cpp": "cpp",
    ".c": "c",
    ".cs": "csharp",
    ".go": "go",
    ".php": "php",
    ".rb": "ruby",
    ".rs": "rust",
    ".kt": "kotlin",
    ".swift": "swift",
    ".sql": "sql",
    ".html": "html",
    ".css": "css",
}


def load(file_path):

    loader = TextLoader(
        str(file_path),
        encoding="utf-8"
    )

    documents = loader.load()

    extension = Path(file_path).suffix.lower()

    language = LANGUAGE_MAP.get(
        extension,
        "text"
    )

    documents = enrich_metadata(
        documents,
        file_path,
        "code"
    )

    for document in documents:

        document.metadata["programming_language"] = language

    return documents