import asyncio
from faster_whisper import WhisperModel
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

# Initialize model (in production, load from config or environment)
model = WhisperModel("large-v2", device="cpu", compute_type="float32")

async def transcribe_audio_chunk(audio_bytes: bytes, language_code: str = "en") -> Dict[str, Any]:
    try:
        segments, info = model.transcribe(
            audio_bytes,
            beam_size=5,
            word_timestamps=True,
            language=language_code
        )
        
        # Convert to readable format
        transcript_segments = []
        for segment in segments:
            transcript_segments.append({
                "start": segment.start,
                "end": segment.end,
                "text": segment.text
            })
        
        return {
            "segments": transcript_segments,
            "language": info.language,
            "duration": info.duration
        }
    except Exception as e:
        logger.error(f"Transcription error: {e}")
        return {"error": str(e)}