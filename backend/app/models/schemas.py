"""
Schemas Pydantic pour la validation des donnees.
"""

from pydantic import BaseModel, Field
from typing import List


class QuestionRequest(BaseModel):
    question: str = Field(..., min_length=3, description="La question juridique")
    k: int = Field(default=5, ge=1, le=20, description="Nombre de documents")


class SourceDocument(BaseModel):
    doc_id: str = ""
    titre: str = ""
    doc_type: str = ""
    date: str = ""
    jurisdiction: str = ""
    excerpt: str = ""


class QuestionResponse(BaseModel):
    answer: str
    sources: List[SourceDocument] = []
    model_used: str = ""
    processing_time: float = 0.0


class HealthResponse(BaseModel):
    status: str
    vectorstore_ready: bool
    document_count: int
    available_models: List[str]


class IndexingRequest(BaseModel):
    force_reindex: bool = False


class IndexingResponse(BaseModel):
    success: bool
    documents_loaded: int
    chunks_created: int
    message: str
