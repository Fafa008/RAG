"""
Service de decoupage des documents.
"""

from typing import List, Dict, Any
from tqdm import tqdm

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from app.config import get_settings


class DocumentChunker:
    def __init__(self):
        settings = get_settings()
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap
        )
    
    def chunk_documents(self, documents: List[Dict[str, Any]]) -> List[Document]:
        chunks = []
        for doc in tqdm(documents, desc="Chunking"):
            for chunk in self.splitter.split_text(doc["page_content"]):
                chunks.append(Document(page_content=chunk, metadata=doc["metadata"].copy()))
        print(f"[INFO] {len(chunks)} chunks crees")
        return chunks