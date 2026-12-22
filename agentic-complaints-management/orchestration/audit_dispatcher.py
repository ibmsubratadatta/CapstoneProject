from typing import Dict, Any, Optional
from sqlalchemy.orm import Session
from mcp.audit_logger import AuditLogger

class AuditDispatcher:
    """Dispatches lifecycle events directly to the compliance audit logger."""

    @staticmethod
    def dispatch(db: Session, complaint_id: str, event_type: str, actor: str, actor_type: str, action_taken: str, payload_snapshot: Optional[Dict[str, Any]] = None):
        return AuditLogger.log_event(
            db=db,
            complaint_id=complaint_id,
            event_type=event_type,
            actor=actor,
            actor_type=actor_type,
            action_taken=action_taken,
            payload_snapshot=payload_snapshot
        )
