from pathlib import Path

from ingestion.pdf_loader import load_pdf


pdf_path = Path("uploaded_files/2024 engineering hiring_Student brochure.pdf")

documents = load_pdf(pdf_path)

print(f"Total Documents: {len(documents)}")

print()

print("First Document")

print("-" * 50)

print(documents[0].page_content[:500])

print()

print("Metadata")

print("-" * 50)

print(documents[0].metadata)