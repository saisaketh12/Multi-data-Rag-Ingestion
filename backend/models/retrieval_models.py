from typing import Optional
from pydantic import BaseModel, Field


class RetrievalRequest(BaseModel):
    query: str = Field(..., description="User search query")
    embedding_model: str = Field(..., description="Embedding model to use")
    top_k: int = Field(default=5, ge=1, le=20)

    source: Optional[str] = None
    document_type: Optional[str] = None
    programming_language: Optional[str] = None