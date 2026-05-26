import os
import time
from typing import List, Dict, Any
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI

from app.models.schemas import QuestionResponse, SourceDocument

class RAGService:
    def __init__(self):
        self.vectorstore = None
        self.embedding_model = None
        self.ready = False
        self.failed_models = []
        self.init_rag_system()

    def init_rag_system(self):
        try:
            # Configuration
            chroma_path = os.getenv("CHROMA_DB_PATH", "./chroma_db")
            embed_model = os.getenv("EMBEDDING_MODEL", "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
            
            # Initialiser les embeddings
            self.embedding_model = HuggingFaceEmbeddings(
                model_name=embed_model
            )
            
            # Charger ChromaDB
            self.vectorstore = Chroma(
                persist_directory=chroma_path,
                embedding_function=self.embedding_model,
                collection_name="droit_malagasy_v3"
            )
            
            self.ready = True
            print("✓ Système RAG initialisé avec succès")
            
        except Exception as e:
            print(f"❌ Erreur initialisation RAG: {e}")
            self.ready = False

    def is_ready(self) -> bool:
        return self.ready and self.vectorstore is not None

    def _load_llm(self):
        
        # Essayer Gemini d'abord
        if "gemini" not in self.failed_models:
            try:
                llm = ChatGoogleGenerativeAI(
                    model="gemini-2.5-flash", 
                    temperature=0
                )
                # Test rapide
                llm.invoke("test")
                return llm, "gemini-2.5-flash"
            except Exception as e:
                print(f"❌ Gemini échoué: {e}")
                self.failed_models.append("gemini")
        
        # Fallback sur OpenAI
        if "openai" not in self.failed_models:
            try:
                llm = ChatOpenAI(
                    model="gpt-4o-mini",
                    temperature=0
                )
                llm.invoke("test")
                return llm, "gpt-4o-mini"
            except Exception as e:
                print(f"❌ OpenAI échoué: {e}")
                self.failed_models.append("openai")
        
        raise RuntimeError("Aucun modèle LLM disponible")

    def ask_question(self, question: str, k: int = 5) -> QuestionResponse:
        if not self.is_ready():
            raise RuntimeError("Système RAG non initialisé")
        
        start_time = time.time()
        
        try:
            # Charger le LLM
            llm, model_used = self._load_llm()
            
            # Configuration du retrieveur
            retriever = self.vectorstore.as_retriever(
                search_kwargs={"k": k}
            )
            
            # Promp template amélioré
            template = """Tu es un expert en droit malgache. Réponds à la question de manière précise et structurée en te basant sur le contexte fourni.

Contexte:
{context}

Question: {question}

Instructions:
- Réponds en français
- Sois précis et cite les articles de loi pertinents
- Structure ta réponse de manière claire
- Si l'information n'est pas dans le contexte, indique-le

Réponse:"""

            prompt = PromptTemplate(
                template=template,
                input_variables=["context", "question"]
            )
            
            # Créer la chaine QA
            qa_chain = RetrievalQA.from_chain_type(
                llm=llm,
                chain_type="stuff",
                retriever=retriever,
                return_source_documents=True,
                chain_type_kwargs={"prompt": prompt}
            )
            
            # Exécuter la requête
            result = qa_chain.invoke({"query": question})
            
            # Formater les sources
            sources = []
            for doc in result.get("source_documents", []):
                sources.append(SourceDocument(
                    content=doc.page_content,
                    titre=doc.metadata.get("titre", "Inconnu"),
                    doc_id=doc.metadata.get("doc_id", "Inconnu"),
                    type=doc.metadata.get("type", "Inconnu"),
                    date=doc.metadata.get("date"),
                    jurisdiction=doc.metadata.get("jurisdiction")
                ))
            
            processing_time = time.time() - start_time
            
            return QuestionResponse(
                question=question,
                answer=result["result"],
                sources=sources,
                processing_time=round(processing_time, 2),
                model_used=model_used
            )
            
        except Exception as e:
            raise RuntimeError(f"Erreur lors de la génération: {str(e)}")

    def get_available_sources(self) -> List[Dict[str, Any]]:
        if not self.is_ready():
            return []
        
        try:
            # Récupérer un échantillon de documents pour avoir les métadonnées
            docs = self.vectorstore.get()
            sources = []
            
            for metadata in docs.get("metadatas", []):
                sources.append({
                    "titre": metadata.get("titre", "Inconnu"),
                    "doc_id": metadata.get("doc_id", "Inconnu"),
                    "type": metadata.get("type", "Inconnu"),
                    "date": metadata.get("date", "Inconnu"),
                    "jurisdiction": metadata.get("jurisdiction", "Inconnu")
                })
            
            return sources
        except Exception as e:
            print(f"Erreur récupération sources: {e}")
            return []

# Instance globale
rag_service = RAGService()
