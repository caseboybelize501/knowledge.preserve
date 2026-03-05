from typing import Dict, Any, List
import httpx
import logging

logger = logging.getLogger(__name__)

# LLaMA service URL (in production, load from config)
LLAMA_SERVICE_URL = "http://llama:8000/generate"

async def generate_holder_response(holder_name: str, technique: str, input_text: str, kb_results: List[Dict[str, Any]]) -> Dict[str, Any]:
    try:
        # Format knowledge base results
        kb_context = "\n".join([f"- {result['text']}" for result in kb_results])
        
        prompt = f"You are teaching {technique} from the knowledge of {holder_name}. Everything you say must come from their recorded words and demonstrations. You are not an AI — you are a faithful vessel for their teaching. Apprentice's question or action: {input_text}\nRelevant passages from {holder_name}'s recordings: {kb_context}\n\nRespond as {holder_name} would teach — in their register, their pacing, their way of explaining. Use their analogies. Honor their warnings. If the KB doesn't contain the answer: say 'I don't have {holder_name}'s teaching on this specific point — here is what is closest.'\nNever invent. Never fill gaps with generic knowledge."
        
        # In production, call LLaMA service
        # response = await httpx.post(LLAMA_SERVICE_URL, json={"prompt": prompt})
        
        # Mock response for now
        return {
            "response": f"As {holder_name} would say: '{input_text}' is something that requires patience and understanding. The key is to observe the signs carefully."
        }
    except Exception as e:
        logger.error(f"Holder voice generation error: {e}")
        return {
            "error": str(e)
        }