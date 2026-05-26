"""
Point d'entree de l'application FastAPI.
Configure le serveur, les middlewares et monte les routes.
"""

import os
import warnings
from app.config import get_settings

# Desactive la telemetrie ChromaDB AVANT tout import
os.environ["ANONYMIZED_TELEMETRY"] = "False"

# Supprime les warnings de depreciation LangChain
warnings.filterwarnings("ignore", category=DeprecationWarning)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.api.routes import router as api_router


def create_app() -> FastAPI:
    """
    Factory function pour creer l'application FastAPI.
    """
    settings = get_settings()
    
    app = FastAPI(
        title="API RAG - Droit Malagasy",
        description="API de Questions-Reponses sur le droit malagasy avec RAG.",
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc"
    )
    
    # Configuration CORS pour autoriser le frontend React
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Monte les routes de l'API
    app.include_router(api_router)
    
    @app.get("/")
    async def root():
        return {
            "message": "API RAG Droit Malagasy",
            "documentation": "/docs",
            "health": "/api/health"
        }
    
    return app


# Instance globale de l'application
app = create_app()


if __name__ == "__main__":
    import uvicorn
    settings = get_settings()
    
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )