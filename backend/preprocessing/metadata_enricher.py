"""
Adds project-specific metadata to LangChain Document objects.
"""

from datetime import datetime
from pathlib import Path

from utils.constants import (
    DOCUMENT_ID,
    DOCUMENT_TYPE,
    INGESTION_TIME,
    VERSION,
)


def enrich_metadata(documents, file_path, document_type):
    """
    Enrich LangChain Document metadata.

    Parameters
    ----------
    documents : list[Document]
        Documents returned by a loader.

    file_path : Path
        Original file path.

    document_type : str
        Example: pdf, docx, txt

    Returns
    -------
    list[Document]
    """

    file_name = Path(file_path).stem

    for index, document in enumerate(documents, start=1):

        document.metadata[DOCUMENT_ID] = f"{file_name}_{index}"

        document.metadata[DOCUMENT_TYPE] = document_type

        document.metadata[INGESTION_TIME] = datetime.now().isoformat()

        document.metadata[VERSION] = "v1"

    return documents