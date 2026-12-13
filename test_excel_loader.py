"""
Test Excel Loader
"""

from pathlib import Path

from ingestion.excel_loader import load


# Change this to your Excel file name
FILE_NAME = "MS_Programs_30_Universities.xlsx"

file_path = Path("uploaded_files") / FILE_NAME

documents = load(file_path)

print(f"\nTotal Documents: {len(documents)}")

if documents:

    print("\nFirst Document")
    print("-" * 50)

    print(documents[0].page_content)

    print("\nMetadata")
    print("-" * 50)

    print(documents[0].metadata)