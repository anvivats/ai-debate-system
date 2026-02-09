"""Moderator - Manages debate flow and state"""
from pydantic import BaseModel, Field
from typing import List


class DebateState(BaseModel):
    """Track debate progress"""
    topic: str
    current_round: int = 0
    max_rounds: int = 4
    history: List[dict] = Field(default_factory=list)


class Moderator:
    """Manages debate flow and rules (no LLM needed)"""
    
    def __init__(self, topic: str, max_rounds: int = 4):
        self.state = DebateState(
            topic=topic,
            max_rounds=max_rounds
        )
    
    def add_argument(self, speaker: str, argument: dict):
        """Record an argument in debate history"""
        self.state.current_round += 1
        self.state.history.append({
            "round": self.state.current_round,
            "speaker": speaker,
            "argument": argument
        })
    
    def get_history_text(self) -> str:
        """Get formatted debate history"""
        if not self.state.history:
            return "No debate history yet."
        
        history = []
        for entry in self.state.history:
            history.append(
                f"Round {entry['round']} - {entry['speaker']}:\n"
                f"Claim: {entry['argument']['main_claim']}\n"
                f"Points: {', '.join(entry['argument']['supporting_points'])}\n"
            )
        return "\n".join(history)
    
    def is_complete(self) -> bool:
        """Check if debate is finished"""
        return self.state.current_round >= self.state.max_rounds
