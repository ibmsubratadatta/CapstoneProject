from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.models.complaint import ComplaintModel
from orchestration.coordinator import MasterOrchestrator

router = APIRouter()

@router.get("/trace/{complaint_id}")
def get_agent_trace(complaint_id: str, db: Session = Depends(get_db)):
    """Replays or inspects the live agent execution trace for a complaint."""
    complaint = db.query(ComplaintModel).filter(
        (ComplaintModel.id == complaint_id) | (ComplaintModel.reference_number == complaint_id)
    ).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")

    orchestrator = MasterOrchestrator()
    trace = orchestrator.execute_pipeline(db, complaint)
    return trace
