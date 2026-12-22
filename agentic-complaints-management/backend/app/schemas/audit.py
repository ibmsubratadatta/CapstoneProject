from typing import Optional, Any, Dict
from pydantic import BaseModel
from datetime import datetime

class AuditEventCreate(BaseModel):
    complaintId: str
    eventType: str
    actor: str
    actorType: str
    actionTaken: str
    payloadSnapshot: Optional[Dict[str, Any]] = None

class AuditEventResponse(BaseModel):
    id: str
    complaint_id: str
    event_type: str
    actor: str
    actor_type: str
    action_taken: str
    payload_snapshot: Optional[Dict[str, Any]] = None
    integrity_hash: str
    timestamp: datetime

    class Config:
        from_attributes = True
