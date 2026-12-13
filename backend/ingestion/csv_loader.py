"""
CSV Loader
"""

import pandas as pd

from langchain_core.documents import Document

from backend.preprocessing.metadata_enricher import enrich_metadata


def load(file_path):

    df = pd.read_csv(file_path)

    documents = []

    for index, row in df.iterrows():

        text = "\n".join(
            f"{column}: {value}"
            for column, value in row.items()
        )

        documents.append(
            Document(
                page_content=text,
                metadata={
                    "row": index + 1,
                    "source": file_path.name
                }
            )
        )

    documents = enrich_metadata(
        documents=documents,
        file_path=file_path,
        document_type="csv"
    )

    return documents