"""Custom LangChain wrapper for Gemini"""
from langchain_core.language_models.llms import BaseLLM
from langchain_core.callbacks.manager import CallbackManagerForLLMRun
from langchain_core.outputs import Generation, LLMResult
from pydantic import Field
from typing import Optional, List, Any
import google.generativeai as genai


class GeminiLLM(BaseLLM):
    """Custom LangChain LLM wrapper for Google Gemini"""
    
    model: str = Field(default="models/gemini-2.0-flash-exp")
    google_api_key: str = Field(default="")
    temperature: float = Field(default=0.7)
    client: Any = Field(default=None)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        genai.configure(api_key=self.google_api_key)
        self.client = genai
    
    @property
    def _llm_type(self) -> str:
        """Return identifier for this LLM"""
        return "google-gemini"
    
    def _generate(
        self,
        prompts: List[str],
        stop: Optional[List[str]] = None,
        run_manager: Optional[CallbackManagerForLLMRun] = None,
        **kwargs: Any,
    ) -> LLMResult:
        """Generate responses for the given prompts"""
        generations = []
        
        for prompt in prompts:
            try:
                model = self.client.GenerativeModel(self.model)
                response = model.generate_content(
                    prompt,
                    generation_config=genai.types.GenerationConfig(
                        temperature=self.temperature,
                    )
                )
                generations.append([Generation(text=response.text)])
            except Exception as e:
                raise Exception(f"Gemini API error: {str(e)}")
        
        return LLMResult(generations=generations)
