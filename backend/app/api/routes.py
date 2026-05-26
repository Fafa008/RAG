"""
Routes API avec indexation amelioree.
"""

import os
os.environ["ANONYMIZED_TELEMETRY"] = "False"
os.environ["CHROMA_TELEMETRY"] = "False"

from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.models.schemas import (
    QuestionRequest, QuestionResponse, HealthResponse,
    IndexingRequest, IndexingResponse
)
from app.services import (
    DocumentLoader, DocumentChunker, VectorStoreService,
    LLMService, QAService
)

router = APIRouter(prefix="/api", tags=["RAG API"])

vectorstore_service = VectorStoreService()
llm_service = LLMService()
qa_service = QAService(vectorstore_service, llm_service)

indexing_status = {"running": False, "progress": "", "error": None}

doc_count = vectorstore_service.get_document_count()
if doc_count > 0:
    print(f"[OK] Base existante: {doc_count} documents")
else:
    print("[INFO] Aucune base. Utilisez POST /api/index")


@router.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(
        status="healthy",
        vectorstore_ready=vectorstore_service.is_initialized(),
        document_count=vectorstore_service.get_document_count(),
        available_models=llm_service.get_available_models()
    )


@router.post("/ask", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):
    if not vectorstore_service.is_initialized():
        raise HTTPException(status_code=503, detail="Base non initialisee")
    try:
        return qa_service.ask(question=request.question, k=request.k)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def run_indexation(force: bool):
    global indexing_status
    try:
        indexing_status = {"running": True, "progress": "Demarrage...", "error": None}
        
        if force:
            vectorstore_service.clear()
        
        loader = DocumentLoader()
        chunker = DocumentChunker()
        
        indexing_status["progress"] = "Chargement fichiers JSONL..."
        documents = loader.load_all()
        
        if not documents:
            indexing_status = {"running": False, "progress": "", "error": "Aucun document"}
            return
        
        indexing_status["progress"] = f"Decoupage {len(documents)} documents..."
        chunks = chunker.chunk_documents(documents)
        
        indexing_status["progress"] = f"Indexation {len(chunks)} chunks..."
        vectorstore_service.add_documents(chunks, batch_size=100)
        
        final_count = vectorstore_service.get_document_count()
        indexing_status = {"running": False, "progress": f"OK: {final_count} chunks", "error": None}
        
    except Exception as e:
        indexing_status = {"running": False, "progress": "", "error": str(e)}


@router.post("/index")
async def index_documents(request: IndexingRequest, background_tasks: BackgroundTasks):
    global indexing_status
    
    if indexing_status["running"]:
        return {"message": "Indexation en cours", "status": indexing_status}
    
    if vectorstore_service.is_initialized() and not request.force_reindex:
        count = vectorstore_service.get_document_count()
        return IndexingResponse(
            success=True, documents_loaded=0, chunks_created=count,
            message=f"Base existante: {count} docs. Utilisez force_reindex=true."
        )
    
    background_tasks.add_task(run_indexation, request.force_reindex)
    return {"message": "Indexation demarree", "status_url": "/api/index/status"}


@router.get("/index/status")
async def get_index_status():
    return {**indexing_status, "document_count": vectorstore_service.get_document_count()}


@router.delete("/index")
async def clear_index():
    vectorstore_service.clear()
    return {"message": "Index efface"}


@router.get("/stats")
async def get_stats():
    return {
        "document_count": vectorstore_service.get_document_count(),
        "is_initialized": vectorstore_service.is_initialized(),
        "indexing_status": indexing_status
    }