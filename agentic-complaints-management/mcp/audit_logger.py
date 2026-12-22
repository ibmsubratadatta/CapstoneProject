import datetime
import hashlib
import json
import uuid
from typing import Dict, Any, Optional
from sqlalchemy.orm import Session
from backend.app.models.audit import AuditEventModel

class AuditLogger:
    """MCP Tool: audit-logger
    Records cryptographic, immutable compliance audit events.
    """

    @staticmethod
    def log_event(db: Session, complaint_id: str, event_type: str, actor: str, actor_type: str, action_taken: str, payload_snapshot: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        event_id = f"EVT-{uuid.uuid4().hex[:10].upper()}"
        ts = datetime.datetime.utcnow()
        
        # Calculate cryptographic integrity hash
        serialized_payload = json.dumps(payload_snapshot or {}, sort_keys=True)
        raw_string = f"{event_id}|{complaint_id}|{event_type}|{actor}|{action_taken}|{ts.isoformat()}|{serialized_payload}"
        integrity_hash = f"sha256:{hashlib.sha256(raw_string.encode()).hexdigest()}"

        audit_entry = AuditEventModel(
            id=event_id,
            complaint_id=complaint_id,
            event_type=event_type,
            actor=actor,
            actor_type=actor_type,
            action_taken=action_taken,
            payload_snapshot=payload_snapshot,
            integrity_hash=integrity_hash,
            timestamp=ts
        )
        db.add(audit_entry)
        db.commit()
        db.refresh(audit_entry)

        return {
            "status": "RECORDED",
            "eventId": event_id,
            "complaintId": complaint_id,
            "timestamp": ts.isoformat(),
            "integrityHash": integrity_hash
        }
