"""
Configuration centralisee de l'application.
Charge les variables d'environnement depuis le fichier .env
"""

import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    """
    Classe de configuration utilisant pydantic-settings.
    
    IMPORTANT: Les noms des attributs doivent correspondre EXACTEMENT
    aux noms des variables dans le fichier .env (en minuscules).
    
    Pydantic convertit automatiquement:
    - GOOGLE_API_KEY dans .env -> google_api_key ici
    - CHUNK_SIZE dans .env -> chunk_size ici
    """
    
    # Cles API pour les modeles LLM (charger depuis .env)
    google_api_key: str = ""
    openai_api_key: str = ""
    deepseek_api_key: str = ""
    
    # Configuration du serveur FastAPI
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True
    
    # Parametres du RAG (chunking et retrieval)
    chunk_size: int = 500
    chunk_overlap: int = 50
    retriever_k: int = 5
    
    # Chemins des donnees et du vectorstore
    jsonl_folder: str = "./data"
    chroma_path: str = "./chroma_db"
    collection_name: str = "droit_malagasy_v3"
    
    # Modele d'embedding multilingue
    embed_model: str = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    
    # Activation des differents modeles LLM
    use_gemini: bool = True
    use_openai: bool = True
    
    # Configuration Pydantic v2
    # extra="ignore" permet d'ignorer les variables .env non definies ici
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"  # Ignore les variables non reconnues au lieu de lever une erreur
    )


@lru_cache()
def get_settings() -> Settings:
    """
    Retourne une instance singleton des parametres.
    Le decorateur lru_cache garantit qu'on ne charge qu'une seule fois.
    """
    return Settings()