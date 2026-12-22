from typing import List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.models.audit import AuditEventModel
from backend.app.schemas.audit import AuditEventResponse

router = APIRouter()

@router.get("", response_model=List[AuditEventResponse])
def get_audit_events(
    complaint_id: Optional[str] = Query(None),
    event_type: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Retrieve compliance audit log entries."""
    query = db.query(AuditEventModel)
    if complaint_id:
        query = query.filter(AuditEventModel.complaint_id == complaint_id)
    if event_type:
        query = query.filter(AuditEventModel.event_type == event_type)
    return query.order_by(AuditEventModel.timestamp.desc()).limit(100).all()
