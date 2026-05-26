# """
# Service de gestion des modeles LLM (Gemini et OpenAI).
# """

import os
from typing import List

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI

from app.config import get_settings


class LLMService:
    def __init__(self):
        self.settings = get_settings()
        self._failed_models: List[str] = []
        self._current_model_name: str = ""
        
        os.environ["GOOGLE_API_KEY"] = self.settings.google_api_key
        os.environ["OPENAI_API_KEY"] = self.settings.openai_api_key
    
    def mark_failed(self, model_name: str):
        if model_name not in self._failed_models:
            self._failed_models.append(model_name)
            print(f"[WARN] Modele desactive: {model_name}")
    
    def get_available_models(self) -> List[str]:
        models = []
        if self.settings.use_gemini and "gemini" not in self._failed_models:
            models.append("gemini")
        if self.settings.use_openai and "openai" not in self._failed_models:
            models.append("openai")
        return models
    
    @property
    def current_model_name(self) -> str:
        return self._current_model_name
    
    def load_llm(self):
        # Tentative avec Gemini
        if self.settings.use_gemini and "gemini" not in self._failed_models:
            try:
                llm = ChatGoogleGenerativeAI(
                    model="gemini-2.5-flash",
                    temperature=0,
                    convert_system_message_to_human=True
                )
                llm.invoke("test")
                self._current_model_name = "gemini-2.5-flash"
                return llm
            except Exception as e:
                print(f"[WARN] Gemini indisponible: {e}")
                self.mark_failed("gemini")
        
        # Fallback sur OpenAI
        if self.settings.use_openai and "openai" not in self._failed_models:
            try:
                llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
                llm.invoke("test")
                self._current_model_name = "gpt-4o-mini"
                return llm
            except Exception as e:
                print(f"[WARN] OpenAI indisponible: {e}")
                self.mark_failed("openai")
        
        raise RuntimeError("Aucun modele LLM disponible. Verifiez vos cles API.")
