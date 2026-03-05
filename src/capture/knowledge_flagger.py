from typing import List, Dict, Any
import re

# Phrases that trigger deeper probe
DEPTH_SIGNALS = [
    "my grandmother used to say...",
    "the old way was...",
    "nobody does this anymore...",
    "you have to know when...",
    "it depends on...",
    "there's a trick to it...",
    "most people get this wrong...",
    "I learned this from...",
    "the hardest part is...",
    "we always said..."
]

# Compile regex patterns for efficiency
SIGNAL_PATTERNS = [re.compile(signal, re.IGNORECASE) for signal in DEPTH_SIGNALS]

async def flag_knowledge_depth(speech_text: str) -> List[str]:
    flags = []
    
    for i, pattern in enumerate(SIGNAL_PATTERNS):
        if pattern.search(speech_text):
            flags.append(DEPTH_SIGNALS[i])
    
    return flags

async def generate_follow_up_question(last_utterance: str, domain: str, session_summary: str, flags: List[str]) -> Dict[str, str]:
    # This would call LLaMA service in production
    # For now, returning mock response
    return {
        "question": f"Can you tell me more about {last_utterance[:20]}...?",
        "rationale": "Deepening exploration of key knowledge point"
    }