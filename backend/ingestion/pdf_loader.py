from langchain_community.document_loaders import PyPDFLoader

from backend.preprocessing.metadata_enricher import enrich_metadata


def load(file_path):

    loader = PyPDFLoader(str(file_path))

    documents = loader.load()

    documents = enrich_metadata(
        documents,
        file_path=file_path,
        document_type="pdf"
    )

    return documents