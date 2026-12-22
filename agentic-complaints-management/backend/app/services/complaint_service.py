import datetime
import uuid
from typing import List, Optional
from sqlalchemy.orm import Session
from backend.app.models.complaint import ComplaintModel
from backend.app.models.evidence import EvidenceRecordModel
from backend.app.models.policy import PolicyDecisionModel
from backend.app.models.approval import ApprovalDecisionModel
from backend.app.models.audit import AuditEventModel
from backend.app.schemas.complaint import ComplaintSubmitRequest
from orchestration.coordinator import MasterOrchestrator
from orchestration.audit_dispatcher import AuditDispatcher

class ComplaintService:
    @staticmethod
    def create_complaint(db: Session, request: ComplaintSubmitRequest) -> ComplaintModel:
        complaint_id = f"CMP-{uuid.uuid4().hex[:8].upper()}"
        count = db.query(ComplaintModel).count() + 1
        ref_number = f"CRB-2026-{count:05d}"

        complaint = ComplaintModel(
            id=complaint_id,
            reference_number=ref_number,
            customer_id=request.customerId,
            channel=request.channel,
            narrative=request.narrative,
            claimed_detriment=request.claimedDetrimentGbp or 0.0,
            status="NEW",
            created_at=datetime.datetime.utcnow(),
            updated_at=datetime.datetime.utcnow()
        )
        db.add(complaint)
        db.commit()
        db.refresh(complaint)

        AuditDispatcher.dispatch(
            db=db,
            complaint_id=complaint.id,
            event_type="COMPLAINT_SUBMITTED",
            actor=f"Customer ({request.customerId})",
            actor_type="CUSTOMER",
            action_taken=f"Complaint lodged via {request.channel}. Ref: {ref_number}",
            payload_snapshot={"narrative": request.narrative, "channel": request.channel}
        )

        return complaint

    @staticmethod
    def process_complaint(db: Session, complaint_id: str):
        complaint = db.query(ComplaintModel).filter(ComplaintModel.id == complaint_id).first()
        if not complaint:
            raise ValueError(f"Complaint {complaint_id} not found")
        
        orchestrator = MasterOrchestrator()
        return orchestrator.execute_pipeline(db, complaint)

    @staticmethod
    def get_complaints(db: Session, status: Optional[str] = None, priority: Optional[str] = None, search: Optional[str] = None) -> List[ComplaintModel]:
        query = db.query(ComplaintModel)
        if status:
            query = query.filter(ComplaintModel.status == status)
        if priority:
            query = query.filter(ComplaintModel.priority == priority)
        if search:
            query = query.filter(
                (ComplaintModel.reference_number.ilike(f"%{search}%")) |
                (ComplaintModel.customer_id.ilike(f"%{search}%")) |
                (ComplaintModel.narrative.ilike(f"%{search}%"))
            )
        return query.order_by(ComplaintModel.created_at.desc()).all()

    @staticmethod
    def get_complaint_detail(db: Session, complaint_id: str):
        complaint = db.query(ComplaintModel).filter(
            (ComplaintModel.id == complaint_id) | (ComplaintModel.reference_number == complaint_id)
        ).first()
        if not complaint:
            return None

        evidence = db.query(EvidenceRecordModel).filter(EvidenceRecordModel.complaint_id == complaint.id).first()
        policy = db.query(PolicyDecisionModel).filter(PolicyDecisionModel.complaint_id == complaint.id).first()
        approvals = db.query(ApprovalDecisionModel).filter(ApprovalDecisionModel.complaint_id == complaint.id).all()
        audit_events = db.query(AuditEventModel).filter(AuditEventModel.complaint_id == complaint.id).order_by(AuditEventModel.timestamp.asc()).all()

        return {
            "complaint": complaint,
            "evidence": evidence,
            "policy": policy,
            "approvals": approvals,
            "auditEvents": audit_events
        }
