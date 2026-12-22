import datetime
import uuid
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.models.complaint import ComplaintModel
from backend.app.models.approval import ApprovalDecisionModel
from backend.app.schemas.approval import ApprovalRequest, ApprovalResponse
from backend.app.schemas.complaint import ComplaintResponse
from orchestration.audit_dispatcher import AuditDispatcher
from mcp.notification_service import NotificationService

router = APIRouter()

@router.get("/pending", response_model=List[ComplaintResponse])
def get_pending_reviews(db: Session = Depends(get_db)):
    """Retrieve all complaints waiting in the supervisor approval queue."""
    return db.query(ComplaintModel).filter(ComplaintModel.status == "PENDING_APPROVAL").order_by(ComplaintModel.created_at.asc()).all()

@router.post("/{complaint_id}/decision", response_model=ApprovalResponse)
def submit_approval_decision(complaint_id: str, payload: ApprovalRequest, db: Session = Depends(get_db)):
    """Supervisor Human-in-the-Loop decision handler."""
    complaint = db.query(ComplaintModel).filter(
        (ComplaintModel.id == complaint_id) | (ComplaintModel.reference_number == complaint_id)
    ).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")

    approval_id = f"APP-{uuid.uuid4().hex[:8].upper()}"
    original_redress = complaint.recommended_redress
    adjusted_redress = payload.adjustedRedress if payload.adjustedRedress is not None else original_redress

    approval = ApprovalDecisionModel(
        id=approval_id,
        complaint_id=complaint.id,
        decision=payload.decision,
        approver_user_id=payload.approverUserId,
        approver_role=payload.approverRole,
        justification=payload.justification,
        original_redress=original_redress,
        adjusted_redress=adjusted_redress,
        decided_at=datetime.datetime.utcnow()
    )
    db.add(approval)

    # State Transition based on decision
    if payload.decision in ["APPROVE", "OVERRIDE_REDRESS"]:
        complaint.status = "RESOLVED"
        complaint.approved_redress = adjusted_redress
        complaint.requires_human_approval = False
        complaint.resolved_at = datetime.datetime.utcnow()
        
        # Dispatch notification
        NotificationService.dispatch(
            complaint_id=complaint.id,
            channel=complaint.channel,
            recipient="customer@clearview.bank",
            letter_content=complaint.customer_letter_text or "",
            is_summary_resolution=(complaint.resolution_type == "SUMMARY_RESOLUTION_COMMUNICATION"),
            requires_approval=True,
            is_approved=True
        )

        AuditDispatcher.dispatch(
            db=db,
            complaint_id=complaint.id,
            event_type="SUPERVISOR_DECISION",
            actor=f"{payload.approverRole} ({payload.approverUserId})",
            actor_type="SUPERVISOR",
            action_taken=f"Approved with redress £{adjusted_redress:.2f}. Justification: {payload.justification}",
            payload_snapshot={"decision": payload.decision, "adjustedRedress": adjusted_redress}
        )
    elif payload.decision == "ESCALATE":
        complaint.status = "ESCALATED"
        AuditDispatcher.dispatch(
            db=db,
            complaint_id=complaint.id,
            event_type="SUPERVISOR_DECISION",
            actor=f"{payload.approverRole} ({payload.approverUserId})",
            actor_type="SUPERVISOR",
            action_taken=f"Escalated to Executive Complaints & Legal Counsel. Reason: {payload.justification}",
            payload_snapshot={"decision": payload.decision}
        )
    elif payload.decision == "REQUEST_EVIDENCE":
        complaint.status = "EVIDENCE_GATHERED"
        AuditDispatcher.dispatch(
            db=db,
            complaint_id=complaint.id,
            event_type="SUPERVISOR_DECISION",
            actor=f"{payload.approverRole} ({payload.approverUserId})",
            actor_type="SUPERVISOR",
            action_taken=f"Re-investigation requested. Notes: {payload.justification}",
            payload_snapshot={"decision": payload.decision}
        )

    db.commit()
    db.refresh(approval)
    return approval
