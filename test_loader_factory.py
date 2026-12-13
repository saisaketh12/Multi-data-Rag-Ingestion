from pathlib import Path

from ingestion.loader_factory import load_document


file_path = Path(
    "uploaded_files\BankStatementChequing.png"
)

documents = load_document(file_path)

print(f"Total Documents: {len(documents)}")

print()

print(documents[0])