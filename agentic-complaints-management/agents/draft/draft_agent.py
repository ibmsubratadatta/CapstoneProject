import time
from typing import Dict, Any
from agents.base_agent import BaseSpecialistAgent

class DraftAgent(BaseSpecialistAgent):
    """Specialist Agent 4: Draft Agent
    Generates customer resolution letters and internal supervisor audit packages.
    """

    def __init__(self):
        super().__init__(
            agent_id="CRB-AGENT-DRAFT",
            agent_name="Draft & Communication Specialist Agent",
            version="1.0.0"
        )

    def run(self, input_context: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        start_time = time.time()
        complaint_id = input_context.get("complaintId", "UNKNOWN")
        ref_no = input_context.get("referenceNumber", complaint_id)
        triage = input_context.get("triage", {})
        evidence = input_context.get("evidence", {})
        policy = input_context.get("policy", {})
        
        customer_name = evidence.get("customerProfile", {}).get("fullName", "Valued Customer")
        is_vulnerable = triage.get("isVulnerable", False)
        requires_approval = policy.get("requiresHumanApproval", False)
        redress_total = policy.get("redressBreakdown", {}).get("totalRedress", 0.0)
        direct_loss = policy.get("redressBreakdown", {}).get("directLoss", 0.0)
        consequential = policy.get("redressBreakdown", {}).get("consequentialLoss", 0.0)
        distress = policy.get("redressBreakdown", {}).get("distressAndInconvenience", 0.0)
        rationale = policy.get("liabilityRationale", "")

        # Determine Communication Type
        if triage.get("priority") == "P2" and redress_total <= 150.00 and not is_vulnerable:
            resolution_type = "SUMMARY_RESOLUTION_COMMUNICATION"
            headline = "Summary Resolution Communication"
        else:
            resolution_type = "FINAL_RESPONSE_LETTER"
            headline = "Final Response Letter"

        # Construct Empathetic Customer Letter
        salutation = f"Dear {customer_name},"
        
        exec_summary = (
            f"Thank you for contacting Clearview Retail Bank regarding your recent complaint (Ref: {ref_no}). "
            f"We take all customer concerns seriously and have completed a thorough investigation into the matter."
        )

        findings_text = (
            f"Following a review of your account records, transaction ledgers, and operational logs, we have established that: "
            f"{rationale}"
        )

        redress_text = (
            f"To put matters right, we are pleased to confirm total redress of £{redress_total:.2f}. "
            f"This comprises:\n"
            f"  • Direct financial reimbursement: £{direct_loss:.2f}\n"
            f"  • Consequential loss reimbursement: £{consequential:.2f}\n"
            f"  • Distress and inconvenience goodwill gesture: £{distress:.2f}\n"
            f"This sum will be credited directly to your nominated Clearview account within 2 business days."
        )

        vulnerability_note = ""
        if is_vulnerable:
            vulnerability_note = (
                "\n\nWe recognize that managing banking matters during challenging personal or health circumstances can be stressful. "
                "Our dedicated Vulnerable Customer Care Unit is here to assist you. If you would like to discuss additional support, "
                "please contact your dedicated care specialist on 0800 018 2000 or visit clearview.bank/support. "
                "Free, confidential independent money and health guidance is also available via StepChange (stepchange.org) and Mind (mind.org.uk)."
            )

        next_steps = (
            f"We consider this matter resolved. However, if you remain dissatisfied with our decision, you have the right to refer "
            f"your complaint to the Financial Ombudsman Service (FOS) free of charge. You must do so within six months of the date of this letter.\n\n"
            f"Financial Ombudsman Service Contact:\n"
            f"Exchange Tower, London, E14 9SR | Tel: 0800 023 4567 | Website: www.financial-ombudsman.org.uk"
        )

        full_letter = f"""CLEARVIEW RETAIL BANK plc
Customer Complaints Resolution Department
25 Bankside Boulevard, London, EC2A 4NE

Date: {time.strftime("%d %B %Y", time.gmtime())}
Complaint Reference: {ref_no}

{salutation}

RE: {headline} – Complaint Investigation Outcome

{exec_summary}

INVESTIGATION FINDINGS
{findings_text}

REDRESS & RESOLUTION
{redress_text}{vulnerability_note}

YOUR RIGHTS (FINANCIAL OMBUDSMAN SERVICE)
{next_steps}

Yours sincerely,

Customer Resolution Services
Clearview Retail Bank plc
"""

        internal_audit = {
            "complaintReference": ref_no,
            "category": triage.get("category"),
            "priority": triage.get("priority"),
            "slaHours": triage.get("slaTargetHours"),
            "liabilityOutcome": policy.get("liabilityOutcome"),
            "totalRedress": redress_total,
            "policiesApplied": policy.get("matchedPolicies", []),
            "fcaClausesCited": policy.get("fcaClausesCited", []),
            "evidenceIntegrityHash": evidence.get("integrityHash"),
            "requiresSupervisorApproval": requires_approval,
            "approvalReasons": policy.get("approvalReasons", [])
        }

        elapsed_ms = (time.time() - start_time) * 1000

        return {
            "complaintId": complaint_id,
            "resolutionType": resolution_type,
            "customerLetter": {
                "salutation": salutation,
                "executiveSummary": exec_summary,
                "investigationFindings": findings_text,
                "redressDetails": redress_text,
                "nextSteps": next_steps,
                "fullLetterText": full_letter
            },
            "fcaNoticeIncluded": True,
            "fosRightsIncluded": True,
            "redressOfferedGbp": redress_total,
            "internalAuditPackage": internal_audit,
            "requiresSupervisorSignoff": requires_approval,
            "draftGeneratedAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "executionDurationMs": round(elapsed_ms, 2)
        }
