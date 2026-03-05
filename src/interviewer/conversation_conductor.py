import json
from typing import Dict, Any
import httpx
import logging

logger = logging.getLogger(__name__)

# LLaMA service URL (in production, load from config)
LLAMA_SERVICE_URL = "http://llama:8000/generate"

async def generate_next_question(last_utterance: str, domain: str, session_summary: str, flags: List[str]) -> Dict[str, Any]:
    try:
        prompt = f"You are a deeply respectful, patient interviewer helping preserve irreplaceable traditional knowledge. The holder has just said:\n{last_utterance}\nDomain: {domain}. Session so far (summary): {session_summary}.\nKnowledge flagged for follow-up: {', '.join(flags)}.\n\nGenerate ONE question that goes one layer deeper into what they just shared.\nRules: Never interrupt a thread to start a new one. Follow curiosity, not a checklist. Honor tangents — they often hold the most. If they mentioned a condition, ask about the condition. If they mentioned a technique, ask what can go wrong. If they mentioned a person they learned from, ask about that person.\nReturn JSON: {{ question: string, rationale: string (not shown to holder) }}"
        
        # In production, call LLaMA service
        # response = await httpx.post(LLAMA_SERVICE_URL, json={"prompt": prompt})
        
        # Mock response for now
        return {
            "question": f"What makes {last_utterance[:20]}... different from other approaches?",
            "rationale": "Exploring unique aspects of knowledge"
        }
    except Exception as e:
        logger.error(f"LLaMA question generation error: {e}")
        return {
            "question": "Can you elaborate on that point?",
            "rationale": "Fallback question"
        }