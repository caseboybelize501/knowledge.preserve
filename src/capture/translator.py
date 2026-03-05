from transformers import MarianMTModel, MarianTokenizer
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

# Preloaded translation models (in production, load dynamically based on language pair)
translation_models = {}

async def translate_text(text: str, source_lang: str, target_lang: str) -> Dict[str, Any]:
    try:
        # Create model key
        model_key = f"{source_lang}-{target_lang}"
        
        # Load model if not already loaded
        if model_key not in translation_models:
            model_name = f"Helsinki-NLP/opus-mt-{source_lang}-{target_lang}"
            tokenizer = MarianTokenizer.from_pretrained(model_name)
            model = MarianMTModel.from_pretrained(model_name)
            translation_models[model_key] = (tokenizer, model)
        
        tokenizer, model = translation_models[model_key]
        
        # Tokenize and translate
        inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
        translated = model.generate(**inputs)
        result = tokenizer.batch_decode(translated, skip_special_tokens=True)
        
        return {
            "translated_text": result[0],
            "source_language": source_lang,
            "target_language": target_lang
        }
    except Exception as e:
        logger.error(f"Translation error: {e}")
        return {"error": str(e)}