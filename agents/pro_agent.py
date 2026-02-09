"""Pro Agent - Uses Groq's Llama (with LangChain)"""
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import List
import os
from dotenv import load_dotenv
import json
import re

load_dotenv()


class Argument(BaseModel):
    """Structured argument output"""
    main_claim: str = Field(description="The primary claim")
    supporting_points: List[str] = Field(description="Exactly 3 supporting points")
    conclusion: str = Field(description="Conclusion")


class CleanJSONParser(PydanticOutputParser):
    """Parser that extracts JSON from text with extra content"""
    
    def parse(self, text: str):
        """Extract and parse JSON, ignoring extra text"""
        
        # Remove common markdown/formatting
        text = text.replace('**Structured argument output**', '')
        text = text.replace('```json', '').replace('```', '')
        text = text.strip()
        
        # Find JSON object
        json_match = re.search(r'\{.*\}', text, re.DOTALL)
        
        if json_match:
            json_str = json_match.group(0)
            try:
                data = json.loads(json_str)
                return self.pydantic_object(**data)
            except json.JSONDecodeError as e:
                raise ValueError(f"Invalid JSON: {e}")
        
        raise ValueError(f"No JSON found in: {text[:200]}")


class ProAgent:
    """LangChain agent using Groq's Llama"""
    
    def __init__(self):
        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.7,
            api_key=os.getenv("GROQ_API_KEY")
        )
        
        self.parser = CleanJSONParser(pydantic_object=Argument)
    
    def opening_argument(self, topic: str) -> Argument:
        """Make opening argument FOR the topic"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a skilled debater arguing FOR the topic.
            Be dominant and win the debate. Make EXACTLY 3 strong supporting points.
            
            IMPORTANT: Return ONLY the JSON object. No extra text, no markdown, no labels.
            
            {format_instructions}"""),
            ("user", """Topic: {topic}

Make your opening argument FOR this topic.

OUTPUT ONLY THE JSON - NOTHING ELSE.""")
        ])
        
        chain = prompt | self.llm | self.parser
        
        result = chain.invoke({
            "topic": topic,
            "format_instructions": self.parser.get_format_instructions()
        })
        
        return result
    
    def rebuttal(self, topic: str, opponent_argument: str, debate_history: str) -> Argument:
        """Rebuttal to opponent's arguments"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are arguing FOR the topic.
            Be dominant and win the debate.
            
            IMPORTANT: Return ONLY the JSON object. No extra text.
            
            {format_instructions}"""),
            ("user", """Previous debate:
{history}

Topic: {topic}
Opponent argued: {opponent}

Your rebuttal (JSON ONLY):""")
        ])
        
        chain = prompt | self.llm | self.parser
        
        result = chain.invoke({
            "topic": topic,
            "opponent": opponent_argument,
            "history": debate_history,
            "format_instructions": self.parser.get_format_instructions()
        })
        
        return result