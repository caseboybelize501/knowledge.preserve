from fastapi import APIRouter, HTTPException, UploadFile, File
from src.models import Session, Holder
from typing import Dict, Any
import uuid

router = APIRouter()

# In-memory storage (in production, use database)
sessions: Dict[str, Session] = {}
holders: Dict[str, Holder] = {}

@router.post("/start")
async def start_session(holder_id: str, domain: str):
    session = Session(holder_id=holder_id, domain=domain, status="active")
    sessions[session.id] = session
    return {"session_id": session.id}

@router.post("/audio_chunk")
async def upload_audio_chunk(session_id: str, audio_file: UploadFile = File(...)):
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # In production, save file and process
    return {"status": "chunk received", "session_id": session_id}

@router.post("/complete")
async def complete_session(session_id: str):
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = sessions[session_id]
    session.status = "completed"
    return {"status": "session completed", "session_id": session_id}

@router.get("/status/{session_id}")
async def get_session_status(session_id: str):
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    return sessions[session_id]