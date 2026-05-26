"""
Service de Questions-Reponses avec RAG.
"""

import time
from typing import List

from langchain.chains.retrieval_qa.base import RetrievalQA
from langchain_core.prompts import PromptTemplate

from app.services.vectorstore import VectorStoreService
from app.services.llm_service import LLMService
from app.models.schemas import QuestionResponse, SourceDocument


class QAService:
    PROMPT_TEMPLATE = """Tu es un assistant juridique specialise dans le droit malagasy.
Reponds de maniere claire et professionnelle. Cite les references des lois.

Contexte:
{context}

Question: {question}

Reponse:"""
    
    def __init__(self, vectorstore_service: VectorStoreService, llm_service: LLMService):
        self.vectorstore = vectorstore_service
        self.llm_service = llm_service
        self.prompt = PromptTemplate(
            input_variables=["context", "question"],
            template=self.PROMPT_TEMPLATE
        )
    
    def ask(self, question: str, k: int = 3) -> QuestionResponse:
        start_time = time.time()
        
        retriever = self.vectorstore.get_retriever(k=k)
        llm = self.llm_service.load_llm()
        
        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            retriever=retriever,
            return_source_documents=True,
            chain_type_kwargs={"prompt": self.prompt}
        )
        
        try:
            result = qa_chain.invoke({"query": question})
            sources = self._parse_sources(result.get("source_documents", []))
            
            return QuestionResponse(
                answer=result["result"],
                sources=sources,
                model_used=self.llm_service.current_model_name,
                processing_time=round(time.time() - start_time, 2)
            )
        except Exception as e:
            if "gemini" in str(e).lower():
                self.llm_service.mark_failed("gemini")
            elif "openai" in str(e).lower():
                self.llm_service.mark_failed("openai")
            return self.ask(question, k)
    
    def _parse_sources(self, source_docs: List) -> List[SourceDocument]:
        sources = []
        for doc in source_docs:
            meta = doc.metadata
            sources.append(SourceDocument(
                doc_id=meta.get("doc_id", ""),
                titre=meta.get("titre", ""),
                doc_type=meta.get("type", ""),
                date=meta.get("date", ""),
                jurisdiction=meta.get("jurisdiction", ""),
                excerpt=doc.page_content[:300] + "..." if len(doc.page_content) > 300 else doc.page_content
            ))
        return sources