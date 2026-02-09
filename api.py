"""FastAPI wrapper for AI Debate System"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from agents import ProAgent, ConAgent, Moderator, Judge
import uvicorn

app = FastAPI(
    title="AI Debate System API",
    description="Multi-model AI debate arena with Groq and Gemini",
    version="1.0.0"
)

# Enable CORS (for frontend access)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Response models
class DebateArgument(BaseModel):
    main_claim: str
    supporting_points: List[str]
    conclusion: str

class JudgementResult(BaseModel):
    winner: str
    pro_score: int
    con_score: int
    reasoning: str

class DebateResult(BaseModel):
    topic: str
    pro_opening: DebateArgument
    con_opening: DebateArgument
    pro_rebuttal: DebateArgument
    con_rebuttal: DebateArgument
    judgement: JudgementResult

class DebateRequest(BaseModel):
    topic: str
    max_rounds: Optional[int] = 4

# Health check
@app.get("/")
async def root():
    return {
        "message": "AI Debate System API",
        "status": "running",
        "docs": "/docs",
        "endpoints": {
            "debate": "/debate",
            "health": "/health"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# Main debate endpoint
@app.post("/debate", response_model=DebateResult)
async def run_debate(request: DebateRequest):
    """
    Run a full AI debate on any topic
    
    - **topic**: The debate topic (e.g., "AI will help humanity")
    - **max_rounds**: Number of rounds (default: 4)
    """
    try:
        # Initialize agents
        pro_agent = ProAgent()
        con_agent = ConAgent()
        moderator = Moderator(topic=request.topic, max_rounds=request.max_rounds)
        judge = Judge()
        
        # Round 1: Opening arguments
        print(f"\n🎭 Starting debate on: {request.topic}")
        
        pro_opening = pro_agent.opening_argument(request.topic)
        moderator.add_argument("pro", pro_opening)
        
        con_opening = con_agent.opening_argument(
            request.topic,
            pro_opening.main_claim
        )
        moderator.add_argument("con", con_opening)
        
        # Round 2: Rebuttals
        debate_history = moderator.get_history()
        
        pro_rebuttal = pro_agent.rebuttal(
            request.topic,
            con_opening.main_claim,
            debate_history
        )
        moderator.add_argument("pro", pro_rebuttal)
        
        con_rebuttal = con_agent.rebuttal(
            request.topic,
            pro_rebuttal.main_claim,
            moderator.get_history()
        )
        moderator.add_argument("con", con_rebuttal)
        
        # Judgement
        final_history = moderator.get_history()
        judgement = judge.judge_debate(request.topic, final_history)
        
        # Return structured result
        return DebateResult(
            topic=request.topic,
            pro_opening=pro_opening,
            con_opening=con_opening,
            pro_rebuttal=pro_rebuttal,
            con_rebuttal=con_rebuttal,
            judgement=judgement
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Quick debate endpoint (single argument)
@app.get("/quick-debate/{topic}")
async def quick_debate(topic: str):
    """Quick debate - just returns opening arguments"""
    try:
        pro_agent = ProAgent()
        con_agent = ConAgent()
        
        pro_arg = pro_agent.opening_argument(topic)
        con_arg = con_agent.opening_argument(topic, pro_arg.main_claim)
        
        return {
            "topic": topic,
            "pro": {
                "claim": pro_arg.main_claim,
                "points": pro_arg.supporting_points,
                "conclusion": pro_arg.conclusion
            },
            "con": {
                "claim": con_arg.main_claim,
                "points": con_arg.supporting_points,
                "conclusion": con_arg.conclusion
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(
        "api:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
