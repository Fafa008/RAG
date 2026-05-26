"""
Service de chargement des documents JSONL.
"""

import os
import json
from glob import glob
from typing import List, Dict, Any
from tqdm import tqdm

from app.config import get_settings


class DocumentLoader:
    def __init__(self):
        self.settings = get_settings()
        self.folder = self.settings.jsonl_folder
    
    def load_all(self) -> List[Dict[str, Any]]:
        documents = []
        pattern = os.path.join(self.folder, "*_normalise.jsonl")
        files = glob(pattern)
        
        if not files:
            print(f"[WARN] Aucun fichier trouve dans {self.folder}")
            return documents
        
        for filepath in files:
            docs_from_file = self._load_single_file(filepath)
            documents.extend(docs_from_file)
        
        print(f"[INFO] Total documents charges: {len(documents)}")
        return documents
    
    def _load_single_file(self, filepath: str) -> List[Dict[str, Any]]:
        documents = []
        filename = os.path.basename(filepath)
        
        with open(filepath, "r", encoding="utf-8") as file:
            for line in tqdm(file, desc=f"Lecture {filename}"):
                try:
                    data = json.loads(line)
                    doc = self._parse_document(data)
                    if doc:
                        documents.append(doc)
                except:
                    continue
        
        return documents
    
    def _parse_document(self, data: Dict[str, Any]) -> Dict[str, Any]:
        texte = data.get("texte", "").strip()
        if not texte:
            return None
        
        metadata = {
            "doc_id": data.get("doc_id", ""),
            "titre": data.get("doc_title", ""),
            "type": data.get("doc_type", ""),
            "date": data.get("doc_date_raw", ""),
            "jurisdiction": data.get("jurisdiction", "")
        }
        
        return {"page_content": texte, "metadata": metadata}
