"""
Excel Loader

Loads Excel (.xlsx/.xls) files.
Each row is converted into a LangChain Document.
"""

import pandas as pd

from langchain_core.documents import Document

from backend.preprocessing.metadata_enricher import enrich_metadata


def load(file_path):
    """
    Load an Excel workbook.

    Each row in every sheet becomes one LangChain Document.
    """

    documents = []

    sheets = pd.read_excel(
        file_path,
        sheet_name=None
    )

    for sheet_name, dataframe in sheets.items():

        dataframe = dataframe.fillna("")

        total_rows = len(dataframe)

        total_columns = len(dataframe.columns)

        column_names = list(dataframe.columns)

        for row_index, row in dataframe.iterrows():

            page_content = "\n".join(
                f"{column}: {value}"
                for column, value in row.items()
            )

            document = Document(
                page_content=page_content,
                metadata={
                    "sheet_name": sheet_name,
                    "row_number": row_index + 1,
                    "total_rows": total_rows,
                    "total_columns": total_columns,
                    "columns": column_names,
                }
            )

            documents.append(document)

    documents = enrich_metadata(
        documents=documents,
        file_path=file_path,
        document_type="excel"
    )

    return documents