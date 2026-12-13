"""
Image Loader

Uses EasyOCR to extract text blocks from an image.
Each detected text block becomes a LangChain Document.
"""

import json

from PIL import Image
import easyocr

from langchain_core.documents import Document

from backend.preprocessing.metadata_enricher import enrich_metadata


reader = easyocr.Reader(["en"], gpu=False)


def load(file_path):

    image = Image.open(file_path)

    results = reader.readtext(str(file_path))

    documents = []

    for index, result in enumerate(results, start=1):

        bbox, text, confidence = result

        document = Document(
            page_content=text,
            metadata={
                "source": file_path.name,
                "text_block": index,
                "ocr_confidence": float(round(confidence, 3)),

                # Convert nested list to JSON string for ChromaDB compatibility
                "bounding_box": json.dumps(
                    [[int(x), int(y)] for x, y in bbox]
                ),

                "image_width": image.width,
                "image_height": image.height,
                "image_format": image.format,
                "ocr_engine": "EasyOCR",
            },
        )

        documents.append(document)

    documents = enrich_metadata(
        documents=documents,
        file_path=file_path,
        document_type="image",
    )

    return documents