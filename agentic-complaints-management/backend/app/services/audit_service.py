from typing import List, Optional
from sqlalchemy.orm import Session
from backend.app.models.audit import AuditEventModel

class AuditService:
    @staticmethod
    def get_events(db: Session, complaint_id: Optional[str] = None, event_type: Optional[str] = None) -> List[AuditEventModel]:
        query = db.query(AuditEventModel)
        if complaint_id:
            query = query.filter(AuditEventModel.complaint_id == complaint_id)
        if event_type:
            query = query.filter(AuditEventModel.event_type == event_type)
        return query.order_by(AuditEventModel.timestamp.desc()).limit(100).all()
