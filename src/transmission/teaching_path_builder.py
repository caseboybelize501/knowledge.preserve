from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)

async def build_teaching_path(knowledge_object: Dict[str, Any], learner_profile: Dict[str, Any]) -> List[Dict[str, Any]]:
    try:
        # Extract techniques from knowledge object
        techniques = knowledge_object.get("knowledge_graph", {}).get("techniques", [])
        
        # Build structured learning sequence
        teaching_path = []
        
        for i, technique in enumerate(techniques):
            teaching_path.append({
                "step": i + 1,
                "technique_id": technique.get("id", ""),
                "name": technique.get("name", "Unknown Technique"),
                "description": technique.get("description", ""),
                "prerequisites": technique.get("prerequisites", []),
                "materials_needed": technique.get("materials", []),
                "context": knowledge_object.get("context", {})
            })
        
        return teaching_path
    except Exception as e:
        logger.error(f"Teaching path building error: {e}")
        return []