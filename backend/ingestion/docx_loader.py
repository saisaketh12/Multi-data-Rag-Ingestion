"""
DOCX Loader
"""

from langchain_community.document_loaders import Docx2txtLoader

from backend.preprocessing.metadata_enricher import enrich_metadata


def load(file_path):

    loader = Docx2txtLoader(str(file_path))

    documents = loader.load()

    documents = enrich_metadata(
        documents=documents,
        file_path=file_path,
        document_type="docx"
    )

    return documents    