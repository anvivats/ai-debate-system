"""Judge Agent - Neutral evaluator using Groq"""
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import List
import os
from dotenv import load_dotenv

load_dotenv()


class Judgment(BaseModel):
    """Judge's decision"""
    winner: str = Field(description="'Pro' or 'Con'")
    reasoning: str = Field(description="Detailed explanation")
    pro_score: int = Field(description="Pro score 0-10", ge=0, le=10)
    con_score: int = Field(description="Con score 0-10", ge=0, le=10)


class Judge:
    """Neutral judge using Groq"""
    
    def __init__(self):
        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.3,
            api_key=os.getenv("GROQ_API_KEY")
        )
        
        self.parser = PydanticOutputParser(pydantic_object=Judgment)
    
    def evaluate(self, topic: str, debate_history: List[dict]) -> Judgment:
        """Evaluate the debate"""
        
        debate_text = self._format_debate(debate_history)
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an impartial debate judge.
Pick a clear winner: 'Pro' or 'Con'.

{format_instructions}"""),
            ("user", "Topic: {topic}\n\nDebate:\n{debate}\n\nYour judgment:")
        ])
        
        # Create chain
        chain = prompt | self.llm | self.parser
        
        result = chain.invoke({
            "topic": topic,
            "debate": debate_text,
            "format_instructions": self.parser.get_format_instructions()
        })
        
        return result
    
    def _format_debate(self, history: List[dict]) -> str:
        formatted = []
        for entry in history:
            arg = entry['argument']
            formatted.append(
                f"\n{entry['speaker']} (Round {entry['round']}):\n"
                f"Claim: {arg['main_claim']}\n"
                f"Points: {', '.join(arg['supporting_points'])}\n"
                f"Conclusion: {arg['conclusion']}"
            )
        return "\n".join(formatted)
