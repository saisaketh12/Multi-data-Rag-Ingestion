"""
TXT Loader
"""

from langchain_community.document_loaders import TextLoader

from backend.preprocessing.metadata_enricher import enrich_metadata


def load(file_path):

    loader = TextLoader(
        str(file_path),
        encoding="utf-8"
    )

    documents = loader.load()

    documents = enrich_metadata(
        documents=documents,
        file_path=file_path,
        document_type="txt"
    )

    return documents