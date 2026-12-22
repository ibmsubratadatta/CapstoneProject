from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.schemas.complaint import ComplaintSubmitRequest, ComplaintResponse, ComplaintDetailResponse
from backend.app.services.complaint_service import ComplaintService

router = APIRouter()

@router.post("/submit", response_model=ComplaintResponse)
def submit_complaint(payload: ComplaintSubmitRequest, db: Session = Depends(get_db)):
    """Omnichannel complaint registration."""
    complaint = ComplaintService.create_complaint(db, payload)
    return complaint

@router.post("/{complaint_id}/process")
def process_complaint_pipeline(complaint_id: str, db: Session = Depends(get_db)):
    """Triggers the full 4-agent execution pipeline."""
    try:
        result = ComplaintService.process_complaint(db, complaint_id)
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("", response_model=List[ComplaintResponse])
def list_complaints(
    status: Optional[str] = Query(None),
    priority: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    """Retrieve filtered list of complaints."""
    return ComplaintService.get_complaints(db, status=status, priority=priority, search=search)

@router.get("/{complaint_id}")
def get_complaint(complaint_id: str, db: Session = Depends(get_db)):
    """Retrieve full detail of a single complaint including evidence, policy and audit trails."""
    detail = ComplaintService.get_complaint_detail(db, complaint_id)
    if not detail:
        raise HTTPException(status_code=404, detail=f"Complaint {complaint_id} not found")
    
    complaint = detail["complaint"]
    evidence = detail["evidence"]
    policy = detail["policy"]
    approvals = detail["approvals"]
    audit_events = detail["auditEvents"]

    return {
        "id": complaint.id,
        "reference_number": complaint.reference_number,
        "customer_id": complaint.customer_id,
        "channel": complaint.channel,
        "narrative": complaint.narrative,
        "category": complaint.category,
        "sub_category": complaint.sub_category,
        "product": complaint.product,
        "sentiment": complaint.sentiment,
        "priority": complaint.priority,
        "is_vulnerable": complaint.is_vulnerable,
        "vulnerability_reasons": complaint.vulnerability_reasons,
        "assigned_team": complaint.assigned_team,
        "status": complaint.status,
        "sla_target_hours": complaint.sla_target_hours,
        "target_resolution_date": complaint.target_resolution_date,
        "statutory_deadline_date": complaint.statutory_deadline_date,
        "claimed_detriment": complaint.claimed_detriment,
        "recommended_redress": complaint.recommended_redress,
        "approved_redress": complaint.approved_redress,
        "requires_human_approval": complaint.requires_human_approval,
        "approval_reasons": complaint.approval_reasons,
        "legal_threat_flag": complaint.legal_threat_flag,
        "confidence_score": complaint.confidence_score,
        "resolution_type": complaint.resolution_type,
        "customer_letter_text": complaint.customer_letter_text,
        "created_at": complaint.created_at,
        "updated_at": complaint.updated_at,
        "resolved_at": complaint.resolved_at,
        "evidence": {
            "customerProfile": evidence.customer_profile if evidence else None,
            "accountDetails": evidence.account_details if evidence else None,
            "relevantTransactions": evidence.relevant_transactions if evidence else [],
            "disputeRecords": evidence.dispute_records if evidence else [],
            "crmInteractions": evidence.crm_interactions if evidence else [],
            "evidenceGaps": evidence.evidence_gaps if evidence else [],
            "integrityHash": evidence.integrity_hash if evidence else None,
            "evidenceSummary": evidence.evidence_summary if evidence else None
        } if evidence else None,
        "policyDecision": {
            "liabilityOutcome": policy.liability_outcome if policy else None,
            "liabilityRationale": policy.liability_rationale if policy else None,
            "matchedPolicies": policy.matched_policies if policy else [],
            "fcaClausesCited": policy.fca_clauses_cited if policy else [],
            "directLoss": policy.direct_loss if policy else 0.0,
            "consequentialLoss": policy.consequential_loss if policy else 0.0,
            "distressInconvenience": policy.distress_inconvenience if policy else 0.0,
            "totalRedress": policy.total_redress if policy else 0.0,
            "confidenceScore": policy.confidence_score if policy else 1.0,
            "policySummary": policy.policy_summary if policy else None
        } if policy else None,
        "approvals": [
            {
                "id": app.id,
                "decision": app.decision,
                "approverUserId": app.approver_user_id,
                "approverRole": app.approver_role,
                "justification": app.justification,
                "adjustedRedress": app.adjusted_redress,
                "decidedAt": app.decided_at
            } for app in approvals
        ],
        "auditEvents": [
            {
                "id": ev.id,
                "eventType": ev.event_type,
                "actor": ev.actor,
                "actorType": ev.actor_type,
                "actionTaken": ev.action_taken,
                "timestamp": ev.timestamp,
                "integrityHash": ev.integrity_hash
            } for ev in audit_events
        ]
    }
