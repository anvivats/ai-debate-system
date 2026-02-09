"""Con Agent - Uses Google Gemini (with LangChain wrapper)"""
from agents.gemini_langchain import GeminiLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import List
import os
from dotenv import load_dotenv

load_dotenv()


class Argument(BaseModel):
    """Structured argument output"""
    main_claim: str = Field(description="The primary claim")
    supporting_points: List[str] = Field(description="Exactly 3 supporting points")
    conclusion: str = Field(description="Conclusion")


class ConAgent:
    """LangChain agent using Google Gemini"""
    
    def __init__(self):
        self.llm = GeminiLLM(
            model="models/gemini-2.5-flash",
            google_api_key=os.getenv("GOOGLE_API_KEY"),
            temperature=0.7
        )
        
        self.parser = PydanticOutputParser(pydantic_object=Argument)
    
    def opening_argument(self, topic: str, pro_argument: str) -> Argument:
        """Make opening argument AGAINST the topic"""
        
        prompt = PromptTemplate.from_template(
            """You are a skilled debater arguing AGAINST the topic.be dominent and make sure to win the debate. Make EXACTLY 3 strong counter-points.

{format_instructions}

Topic: {topic}
Pro argued: {pro_arg}

Your counter-argument:"""
        )
        
        chain = prompt | self.llm | self.parser
        
        result = chain.invoke({
            "topic": topic,
            "pro_arg": pro_argument,
            "format_instructions": self.parser.get_format_instructions()
        })
        
        return result
    
    def rebuttal(self, topic: str, opponent_argument: str, debate_history: str) -> Argument:
        """Final rebuttal"""
        
        prompt = PromptTemplate.from_template(
            """You are arguing AGAINST the topic. be dominent and make sure to win the debate.

Previous debate:
{history}

{format_instructions}

Topic: {topic}
Opponent: {opponent}

Your final rebuttal:"""
        )
        
        chain = prompt | self.llm | self.parser
        
        result = chain.invoke({
            "topic": topic,
            "opponent": opponent_argument,
            "history": debate_history,
            "format_instructions": self.parser.get_format_instructions()
        })
        
        return result
