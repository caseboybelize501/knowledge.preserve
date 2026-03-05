from typing import Dict, Any, List
from src.models import AccessPolicy
import logging

logger = logging.getLogger(__name__)

# In-memory access policies (in production, use database)
access_policies: Dict[str, AccessPolicy] = {}

async def check_access(object_id: str, user_id: str, required_level: str) -> bool:
    # Get the object's access policy
    if object_id not in access_policies:
        return False  # Default to no access if no policy set
    
    policy = access_policies[object_id]
    
    # Check access level
    if required_level == "holder_only" and policy.level == "holder_only":
        return True
    elif required_level == "community" and policy.level in ["community", "public"]:
        return True
    elif required_level == "public" and policy.level == "public":
        return True
    
    return False

async def update_access_policy(object_id: str, new_policy: AccessPolicy) -> bool:
    try:
        access_policies[object_id] = new_policy
        return True
    except Exception as e:
        logger.error(f"Access policy update error: {e}")
        return False