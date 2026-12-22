import datetime
import time
import uuid
from typing import Dict, Any, List
from sqlalchemy.orm import Session

from backend.app.models.complaint import ComplaintModel
from backend.app.models.evidence import EvidenceRecordModel
from backend.app.models.policy import PolicyDecisionModel
from orchestration.state_machine import ComplaintState, ComplaintStateMachine
from orchestration.guardrails import DeterministicGuardrailEngine
from orchestration.audit_dispatcher import AuditDispatcher
from agents.triage.triage_agent import TriageAgent
from agents.evidence.evidence_agent import EvidenceAgent
from agents.policy.policy_agent import PolicyAgent
from agents.draft.draft_agent import DraftAgent
from mcp.notification_service import NotificationService

class MasterOrchestrator:
    """Master Orchestrator coordinating the 4 specialist agents, state transitions, and guardrails."""

    def __init__(self):
        self.triage_agent = TriageAgent()
        self.evidence_agent = EvidenceAgent()
        self.policy_agent = PolicyAgent()
        self.draft_agent = DraftAgent()

    def execute_pipeline(self, db: Session, complaint: ComplaintModel) -> Dict[str, Any]:
        pipeline_start_time = time.time()
        step_telemetry: List[Dict[str, Any]] = []

        context = {
            "complaintId": complaint.id,
            "referenceNumber": complaint.reference_number,
            "customerId": complaint.customer_id,
            "channel": complaint.channel,
            "narrative": complaint.narrative,
            "claimedDetrimentGbp": complaint.claimed_detriment,
            "submittedAt": complaint.created_at.isoformat() if complaint.created_at else None
        }

        # -------------------------------------------------------------
        # STEP 1: TRIAGE AGENT
        # -------------------------------------------------------------
        triage_output = self.triage_agent.run(context)
        context["triage"] = triage_output
        
        complaint.category = triage_output["category"]
        complaint.sub_category = triage_output["subCategory"]
        complaint.product = triage_output["product"]
        complaint.sentiment = triage_output["sentiment"]
        complaint.priority = triage_output["priority"]
        complaint.is_vulnerable = triage_output["isVulnerable"]
        complaint.vulnerability_reasons = triage_output["vulnerabilityReasons"]
        complaint.assigned_team = triage_output["recommendedTeam"]
        complaint.sla_target_hours = triage_output["slaTargetHours"]
        complaint.target_resolution_date = datetime.datetime.utcnow() + datetime.timedelta(hours=triage_output["slaTargetHours"])
        complaint.statutory_deadline_date = datetime.datetime.utcnow() + datetime.timedelta(days=56)
        complaint.status = ComplaintState.TRIAGED.value
        db.commit()

        AuditDispatcher.dispatch(
            db=db,
            complaint_id=complaint.id,
            event_type="TRIAGE_COMPLETED",
            actor="Triage Specialist Agent",
            actor_type="AGENT",
            action_taken=triage_output["triageSummary"],
            payload_snapshot=triage_output
        )

        step_telemetry.append({
            "agentName": "Triage Agent",
            "status": "COMPLETED",
            "durationMs": triage_output.get("executionDurationMs", 50.0),
            "confidenceScore": triage_output.get("confidenceScore", 0.98),
            "inputData": {"narrative": complaint.narrative, "channel": complaint.channel},
            "outputData": triage_output,
            "knowledgeCitations": ["FCA DISP 1.3", "KB-CRB-TAX-002"],
            "mcpToolsInvoked": ["context-broker-hybrid-query"]
        })

        # -------------------------------------------------------------
        # STEP 2: EVIDENCE AGENT
        # -------------------------------------------------------------
        evidence_output = self.evidence_agent.run(context, db=db)
        context["evidence"] = evidence_output

        # Persist Evidence Record
        ev_record = db.query(EvidenceRecordModel).filter(EvidenceRecordModel.complaint_id == complaint.id).first()
        if not ev_record:
            ev_record = EvidenceRecordModel(
                id=f"EV-{uuid.uuid4().hex[:8].upper()}",
                complaint_id=complaint.id,
                customer_id=complaint.customer_id,
                customer_profile=evidence_output.get("customerProfile"),
                account_details=evidence_output.get("accountDetails"),
                relevant_transactions=evidence_output.get("relevantTransactions"),
                dispute_records=evidence_output.get("disputeRecords"),
                crm_interactions=evidence_output.get("crmInteractions"),
                evidence_gaps=evidence_output.get("evidenceGaps"),
                integrity_hash=evidence_output.get("integrityHash", "hash"),
                evidence_summary=evidence_output.get("evidenceSummary")
            )
            db.add(ev_record)
        else:
            ev_record.customer_profile = evidence_output.get("customerProfile")
            ev_record.account_details = evidence_output.get("accountDetails")
            ev_record.relevant_transactions = evidence_output.get("relevantTransactions")
            ev_record.evidence_summary = evidence_output.get("evidenceSummary")

        complaint.status = ComplaintState.EVIDENCE_GATHERED.value
        db.commit()

        AuditDispatcher.dispatch(
            db=db,
            complaint_id=complaint.id,
            event_type="EVIDENCE_HARVESTED",
            actor="Evidence Specialist Agent",
            actor_type="AGENT",
            action_taken=evidence_output["evidenceSummary"],
            payload_snapshot=evidence_output
        )

        step_telemetry.append({
            "agentName": "Evidence Agent",
            "status": "COMPLETED",
            "durationMs": evidence_output.get("executionDurationMs", 120.0),
            "confidenceScore": 0.99,
            "inputData": {"customerId": complaint.customer_id, "category": complaint.category},
            "outputData": evidence_output,
            "knowledgeCitations": ["Core Banking Ledger", "ATM Switch Electronic Journal"],
            "mcpToolsInvoked": ["secure-query-executor"]
        })

        # -------------------------------------------------------------
        # STEP 3: POLICY AGENT
        # -------------------------------------------------------------
        policy_output = self.policy_agent.run(context)
        context["policy"] = policy_output

        # Persist Policy Decision
        pol_record = db.query(PolicyDecisionModel).filter(PolicyDecisionModel.complaint_id == complaint.id).first()
        redress_bk = policy_output.get("redressBreakdown", {})
        if not pol_record:
            pol_record = PolicyDecisionModel(
                id=f"POL-{uuid.uuid4().hex[:8].upper()}",
                complaint_id=complaint.id,
                liability_outcome=policy_output.get("liabilityOutcome"),
                liability_rationale=policy_output.get("liabilityRationale"),
                matched_policies=policy_output.get("matchedPolicies"),
                fca_clauses_cited=policy_output.get("fcaClausesCited"),
                direct_loss=redress_bk.get("directLoss", 0.0),
                consequential_loss=redress_bk.get("consequentialLoss", 0.0),
                distress_inconvenience=redress_bk.get("distressAndInconvenience", 0.0),
                total_redress=redress_bk.get("totalRedress", 0.0),
                requires_human_approval=policy_output.get("requiresHumanApproval", False),
                approval_reasons=policy_output.get("approvalReasons", []),
                confidence_score=policy_output.get("confidenceScore", 1.0),
                policy_summary=policy_output.get("policyAssessmentSummary")
            )
            db.add(pol_record)
        else:
            pol_record.liability_outcome = policy_output.get("liabilityOutcome")
            pol_record.total_redress = redress_bk.get("totalRedress", 0.0)

        complaint.recommended_redress = redress_bk.get("totalRedress", 0.0)
        complaint.confidence_score = policy_output.get("confidenceScore", 1.0)
        complaint.status = ComplaintState.POLICY_EVALUATED.value
        db.commit()

        AuditDispatcher.dispatch(
            db=db,
            complaint_id=complaint.id,
            event_type="POLICY_EVALUATED",
            actor="Policy & Redress Specialist Agent",
            actor_type="AGENT",
            action_taken=policy_output["policyAssessmentSummary"],
            payload_snapshot=policy_output
        )

        step_telemetry.append({
            "agentName": "Policy Agent",
            "status": "COMPLETED",
            "durationMs": policy_output.get("executionDurationMs", 85.0),
            "confidenceScore": policy_output.get("confidenceScore", 0.98),
            "inputData": {"triageCategory": complaint.category, "claimedDetriment": complaint.claimed_detriment},
            "outputData": policy_output,
            "knowledgeCitations": policy_output.get("fcaClausesCited", []) + policy_output.get("matchedPolicies", []),
            "mcpToolsInvoked": ["context-broker-hybrid-query"]
        })

        # -------------------------------------------------------------
        # STEP 4: DRAFT AGENT
        # -------------------------------------------------------------
        draft_output = self.draft_agent.run(context)
        context["draft"] = draft_output

        complaint.resolution_type = draft_output["resolutionType"]
        complaint.customer_letter_text = draft_output["customerLetter"]["fullLetterText"]
        complaint.status = ComplaintState.DRAFTED.value
        db.commit()

        AuditDispatcher.dispatch(
            db=db,
            complaint_id=complaint.id,
            event_type="DRAFT_GENERATED",
            actor="Draft & Communication Specialist Agent",
            actor_type="AGENT",
            action_taken=f"Generated {draft_output['resolutionType']} with FOS referral rights.",
            payload_snapshot={"resolutionType": draft_output["resolutionType"], "redressOffered": draft_output["redressOfferedGbp"]}
        )

        step_telemetry.append({
            "agentName": "Draft Agent",
            "status": "COMPLETED",
            "durationMs": draft_output.get("executionDurationMs", 95.0),
            "confidenceScore": 0.99,
            "inputData": {"customer": evidence_output.get("customerProfile", {}).get("fullName"), "redressTotal": complaint.recommended_redress},
            "outputData": {"resolutionType": draft_output["resolutionType"], "fullLetterSnippet": draft_output["customerLetter"]["fullLetterText"][:200] + "..."},
            "knowledgeCitations": ["FCA DISP 1.5/1.6", "FOS Referral Leaflet"],
            "mcpToolsInvoked": ["notification-service"]
        })

        # -------------------------------------------------------------
        # STEP 5: DETERMINISTIC GUARDRAIL EVALUATION & HITL GATE
        # -------------------------------------------------------------
        req_approval, approval_reasons, flags = DeterministicGuardrailEngine.evaluate(triage_output, policy_output)
        complaint.requires_human_approval = req_approval
        complaint.approval_reasons = approval_reasons
        complaint.legal_threat_flag = flags.get("legalThreatEscalated", False)

        if req_approval:
            complaint.status = ComplaintState.PENDING_APPROVAL.value
            db.commit()
            AuditDispatcher.dispatch(
                db=db,
                complaint_id=complaint.id,
                event_type="GUARDRAIL_TRIGGERED",
                actor="Deterministic Guardrail Engine",
                actor_type="SYSTEM",
                action_taken=f"Mandatory Human Review Gate Activated: {', '.join(approval_reasons)}",
                payload_snapshot={"reasons": approval_reasons, "flags": flags}
            )
        else:
            # Safe for straight-through resolution
            complaint.status = ComplaintState.RESOLVED.value
            complaint.approved_redress = complaint.recommended_redress
            complaint.resolved_at = datetime.datetime.utcnow()
            db.commit()

            NotificationService.dispatch(
                complaint_id=complaint.id,
                channel=complaint.channel,
                recipient=evidence_output.get("customerProfile", {}).get("email", "customer@clearview.bank"),
                letter_content=complaint.customer_letter_text,
                is_summary_resolution=(complaint.resolution_type == "SUMMARY_RESOLUTION_COMMUNICATION"),
                requires_approval=False,
                is_approved=True
            )

            AuditDispatcher.dispatch(
                db=db,
                complaint_id=complaint.id,
                event_type="CUSTOMER_DISPATCHED",
                actor="Notification Service",
                actor_type="SYSTEM",
                action_taken="Straight-through resolution communication dispatched to customer.",
                payload_snapshot={"channel": complaint.channel, "redress": complaint.approved_redress}
            )

        total_duration_ms = (time.time() - pipeline_start_time) * 1000

        return {
            "complaintId": complaint.id,
            "referenceNumber": complaint.reference_number,
            "overallStatus": complaint.status,
            "requiresHumanApproval": complaint.requires_human_approval,
            "approvalReasons": complaint.approval_reasons,
            "totalDurationMs": round(total_duration_ms, 2),
            "guardrailsTriggered": flags,
            "steps": step_telemetry
        }
