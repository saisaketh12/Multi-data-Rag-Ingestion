from pathlib import Path
import shutil

from fastapi import UploadFile

from backend.pipeline.ingestion_pipeline import run_pipeline

UPLOAD_FOLDER = Path("uploaded_files")
UPLOAD_FOLDER.mkdir(exist_ok=True)


class IngestionService:

    @staticmethod
    def ingest(
        file: UploadFile,
        chunk_size: int,
        chunk_overlap: int,
        embedding_model: str,
    ):

        # Save uploaded file
        file_path = UPLOAD_FOLDER / file.filename

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Run existing pipeline
        result = run_pipeline(
            file_path=file_path,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            embedding_model=embedding_model,
        )

        # Convert PipelineResult to JSON
        return {

            "statistics": {

                "document_count":
                    result.statistics.document_count,

                "chunk_count":
                    result.statistics.chunk_count,

                "embedding_count":
                    result.statistics.embedding_count,

                "embedding_dimension":
                    result.statistics.embedding_dimension,

                "vector_count":
                    result.statistics.vector_count,

                "collection_name":
                    result.statistics.collection_name,

            },

            "message":
                "Document ingested successfully."

        }