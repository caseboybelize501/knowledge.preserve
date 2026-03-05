from fastapi import APIRouter, HTTPException
from src.models import LearningSession
from typing import Dict, Any
import uuid

router = APIRouter()

# In-memory storage (in production, use database)
learning_sessions: Dict[str, LearningSession] = {}

@router.post("/start")
async def start_learning_session(technique_id: str, learner_id: str):
    session = LearningSession(
        technique_id=technique_id,
        learner_id=learner_id,
        holder_id="",
        status="active"
    )
    learning_sessions[session.id] = session
    return {"session_id": session.id}

@router.post("/message")
async def send_message(session_id: str, message: str):
    if session_id not in learning_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # In production, this would call the holder voice curator
    # For now, returning mock response
    return {
        "response": f"Based on {message}, here's what I learned from the knowledge holder...",
        "session_id": session_id
    }

@router.get("/session/{session_id}")
async def get_session(session_id: str):
    if session_id not in learning_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    return learning_sessions[session_id]