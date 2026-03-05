from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid

class Holder(BaseModel):
    id: str = str(uuid.uuid4())
    name: str
    community_id: str
    language: str
    contact_info: Optional[str] = None
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()


class Session(BaseModel):
    id: str = str(uuid.uuid4())
    holder_id: str
    domain: str
    status: str  # "active", "completed", "failed"
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()
    audio_file_path: Optional[str] = None
    transcript: Optional[str] = None
    knowledge_object_id: Optional[str] = None


class Technique(BaseModel):
    id: str = str(uuid.uuid4())
    name: str
    description: str
    domain: str
    holder_id: str
    created_at: datetime = datetime.now()


class KnowledgeObject(BaseModel):
    object_id: str = str(uuid.uuid4())
    holder_id: str
    session_ids: List[str]
    domain: str
    original_language: str
    title: str
    audio_segments: List[Dict]
    transcript: Dict[str, str]
    knowledge_graph: Dict[str, Any]
    teaching_notes: str
    context: Dict[str, str]
    access_policy: Dict[str, Any]
    lineage: Dict[str, Any]
    urgency_flag: bool = False
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()


class AccessPolicy(BaseModel):
    level: str  # "holder_only", "community", "public"
    approved_by: List[str]
    community_id: Optional[str] = None


class LearningSession(BaseModel):
    id: str = str(uuid.uuid4())
    technique_id: str
    learner_id: str
    holder_id: str
    status: str  # "active", "completed", "failed"
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()