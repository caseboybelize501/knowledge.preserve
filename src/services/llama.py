from fastapi import APIRouter, HTTPException
import httpx
from typing import Dict, Any
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

# LLaMA service URL (in production, load from config)
LLAMA_SERVICE_URL = "http://llama:8000/generate"

@router.post("/generate")
async def generate_text(prompt: Dict[str, Any]):
    try:
        # In production, call LLaMA service
        # response = await httpx.post(LLAMA_SERVICE_URL, json=prompt)
        
        # Mock response for now
        return {
            "generated_text": f"Mock response to: {prompt.get('prompt', 'no prompt')[:50]}..."
        }
    except Exception as e:
        logger.error(f"LLaMA generation error: {e}")
        raise HTTPException(status_code=500, detail="LLaMA service unavailable")