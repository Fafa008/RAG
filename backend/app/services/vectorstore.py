"""
Service de gestion du VectorStore ChromaDB 1.x
"""

import os
from typing import List, Optional

os.environ["ANONYMIZED_TELEMETRY"] = "False"
os.environ["CHROMA_TELEMETRY"] = "False"

from tqdm import tqdm
import chromadb
from chromadb.config import Settings as ChromaSettings

from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

from app.config import get_settings


class VectorStoreService:
    def __init__(self):
        self.settings = get_settings()
        self._vectordb: Optional[Chroma] = None
        self._embedding: Optional[HuggingFaceEmbeddings] = None
        self._chroma_client = None
        
        print(f"[INFO] Chemin ChromaDB: {self.settings.chroma_path}")
        print(f"[INFO] Collection: {self.settings.collection_name}")
    
    @property
    def chroma_client(self):
        if self._chroma_client is None:
            self._chroma_client = chromadb.PersistentClient(
                path=self.settings.chroma_path,
                settings=ChromaSettings(anonymized_telemetry=False)
            )
        return self._chroma_client
    
    @property
    def embedding(self) -> HuggingFaceEmbeddings:
        if self._embedding is None:
            print(f"[INFO] Chargement embedding: {self.settings.embed_model}")
            self._embedding = HuggingFaceEmbeddings(
                model_name=self.settings.embed_model
            )
        return self._embedding
    
    @property
    def vectordb(self) -> Chroma:
        if self._vectordb is None:
            print(f"[INFO] Chargement base: {self.settings.chroma_path}")
            self._vectordb = Chroma(
                client=self.chroma_client,
                collection_name=self.settings.collection_name,
                embedding_function=self.embedding
            )
        return self._vectordb
    
    def is_initialized(self) -> bool:
        try:
            return self.get_document_count() > 0
        except:
            return False
    
    def get_document_count(self) -> int:
        try:
            col = self.chroma_client.get_or_create_collection(self.settings.collection_name)
            return col.count()
        except:
            return 0
    
    def add_documents(self, chunks: List[Document], batch_size: int = 500) -> int:
        print(f"[INFO] Ajout de {len(chunks)} chunks...")
        for i in tqdm(range(0, len(chunks), batch_size), desc="Indexation"):
            self.vectordb.add_documents(chunks[i:i + batch_size])
        return self.get_document_count()
    
    def get_retriever(self, k: int = None):
        if k is None:
            k = self.settings.retriever_k
        return self.vectordb.as_retriever(search_kwargs={"k": k})
    
    def clear(self):
        try:
            self.chroma_client.delete_collection(self.settings.collection_name)
            self._vectordb = None
        except:
            pass