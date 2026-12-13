"""
JSON Loader
"""

import json

from langchain_core.documents import Document

from backend.preprocessing.metadata_enricher import enrich_metadata


def load(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    documents = []

    if isinstance(data, list):

        for index, item in enumerate(data):

            documents.append(
                Document(
                    page_content=json.dumps(item, indent=2),
                    metadata={
                        "record": index + 1,
                        "source": file_path.name
                    }
                )
            )

    else:

        documents.append(
            Document(
                page_content=json.dumps(data, indent=2),
                metadata={
                    "source": file_path.name
                }
            )
        )

    documents = enrich_metadata(
        documents=documents,
        file_path=file_path,
        document_type="json"
    )

    return documents