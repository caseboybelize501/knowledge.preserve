from fastapi import APIRouter, HTTPException
from src.models import KnowledgeObject, AccessPolicy
from typing import List, Dict, Any
import uuid

router = APIRouter()

# In-memory storage (in production, use database)
knowledge_objects: Dict[str, KnowledgeObject] = {}
access_policies: Dict[str, AccessPolicy] = {}

@router.post("/objects")
async def create_knowledge_object(knowledge_object: KnowledgeObject):
    knowledge_objects[knowledge_object.object_id] = knowledge_object
    return {"status": "created", "object_id": knowledge_object.object_id}

@router.get("/objects")
async def get_knowledge_objects(limit: int = 100, offset: int = 0):
    # In production, implement proper filtering based on access control
    return list(knowledge_objects.values())[offset:offset+limit]

@router.get("/object/{object_id}")
async def get_knowledge_object(object_id: str):
    if object_id not in knowledge_objects:
        raise HTTPException(status_code=404, detail="Knowledge object not found")
    return knowledge_objects[object_id]

@router.put("/object/{object_id}/access")
async def update_access_policy(object_id: str, policy: AccessPolicy):
    if object_id not in knowledge_objects:
        raise HTTPException(status_code=404, detail="Knowledge object not found")
    
    # Update access policy
    access_policies[object_id] = policy
    return {"status": "access policy updated"}

@router.get("/urgency-flags")
async def get_urgency_flags():
    # Return knowledge objects flagged as urgent
    urgent_objects = [obj for obj in knowledge_objects.values() if obj.urgency_flag]
    return urgent_objects