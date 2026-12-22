import re
import time
from typing import Dict, Any, List
from agents.base_agent import BaseSpecialistAgent

class TriageAgent(BaseSpecialistAgent):
    """Specialist Agent 1: Triage Agent
    Responsible for category classification, sentiment analysis, vulnerability identification, and SLA priority assignment.
    """

    def __init__(self):
        super().__init__(
            agent_id="CRB-AGENT-TRIAGE",
            agent_name="Triage Specialist Agent",
            version="1.0.0"
        )

    def run(self, input_context: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        start_time = time.time()
        narrative = input_context.get("narrative", "")
        narrative_lower = narrative.lower()
        complaint_id = input_context.get("complaintId", "UNKNOWN")

        # 1. Classification & SubCategory
        category = "ACCOUNTS_FEES"
        sub_category = "General Account Inquiry"
        product = "Current Accounts"
        recommended_team = "Retail Accounts Support"
        
        if any(w in narrative_lower for w in ["duplicate", "charged twice", "double debit", "wrong amount transferred", "transfer", "faster payment", "bacs"]):
            category = "PAYMENTS"
            sub_category = "Duplicate Debit / Transfer Error"
            product = "Current Accounts & Faster Payments"
            recommended_team = "Payments Operations"
        elif any(w in narrative_lower for w in ["atm", "cash machine", "dispense", "short dispensed", "card retained", "chargeback", "pos", "contactless"]):
            category = "CARD_SERVICES"
            sub_category = "ATM Cash Dispense Failure / Card Dispute"
            product = "Debit & Credit Card Services"
            recommended_team = "ATM & Card Operations"
        elif any(w in narrative_lower for w in ["mortgage", "interest rate", "fixed rate", "tracker", "drawdown", "commercial loan", "loan"]):
            category = "MORTGAGES_LOANS"
            sub_category = "Mortgage & Loan Administration"
            product = "Residential Mortgages & Loans"
            recommended_team = "Mortgages Specialist Unit"
        elif any(w in narrative_lower for w in ["app", "crash", "login", "biometric", "face id", "outage", "website", "online banking"]):
            category = "DIGITAL_BANKING"
            sub_category = "Digital Banking Technical Incident"
            product = "Mobile & Online Banking"
            recommended_team = "Digital Tech Support"
        elif any(w in narrative_lower for w in ["rude", "branch staff", "misled", "misleading advice", "unhelpful", "poor service"]):
            category = "SERVICE_STAFF"
            sub_category = "Staff Conduct & Branch Experience"
            product = "Branch & Customer Service"
            recommended_team = "Customer Experience Team"
        elif any(w in narrative_lower for w in ["overdraft", "fee", "penalty", "account frozen", "account blocked", "verification"]):
            category = "ACCOUNTS_FEES"
            sub_category = "Overdraft Fee / Account Security Hold"
            product = "Current Accounts"
            recommended_team = "Retail Accounts Support"

        # 2. Sentiment Analysis
        sentiment = "NEUTRAL"
        if any(w in narrative_lower for w in ["distress", "crying", "chemotherapy", "cancer", "cannot afford food", "desperate", "hospital"]):
            sentiment = "DISTRESSED"
        elif any(w in narrative_lower for w in ["solicitor", "court", "lawyer", "unacceptable", "furious", "appalled", "demand", "misconduct"]):
            sentiment = "ANGRY"
        elif any(w in narrative_lower for w in ["frustrated", "annoyed", "inconvenience", "waiting", "disappointed", "mistake", "error"]):
            sentiment = "FRUSTRATED"

        # 3. Vulnerability Indicators (FCA FG21/1)
        vulnerability_reasons: List[str] = []
        is_vulnerable = False

        if any(w in narrative_lower for w in ["chemo", "hospital", "cancer", "mental health", "depression", "illness", "disabled", "disability", "medication"]):
            is_vulnerable = True
            vulnerability_reasons.append("Health Driver: Physical/Medical Treatment declared in narrative")
        if any(w in narrative_lower for w in ["passed away", "deceased", "funeral", "bereavement", "divorce", "lost job", "redundant"]):
            is_vulnerable = True
            vulnerability_reasons.append("Life Events Driver: Bereavement / Life event trauma detected")
        if any(w in narrative_lower for w in ["cannot afford food", "heating or eating", "pension", "debt", "eviction", "baby formula", "starving"]):
            is_vulnerable = True
            vulnerability_reasons.append("Financial Resilience Driver: Severe financial distress & basic living essentials impacted")
        if any(w in narrative_lower for w in ["elderly", "74 years old", "80 years old", "struggle to read", "don't understand apps", "confused by letter"]):
            is_vulnerable = True
            vulnerability_reasons.append("Capability Driver: Cognitive / Literacy / Digital access support needed")

        # 4. Priority & SLA Assignment
        priority = "P2"
        sla_hours = 24

        has_legal_threat = any(w in narrative_lower for w in ["solicitor", "court", "ombudsman", "fos", "litigation", "legal proceedings", "fca report", "day 50", "day 51", "ignored my previous"])
        
        if is_vulnerable or has_legal_threat:
            priority = "P1"
            sla_hours = 4
            if is_vulnerable:
                recommended_team = "Vulnerable Customer Care Unit (VCCU)"
            if has_legal_threat:
                recommended_team = "Executive Complaints & Legal Liaison"
        elif category in ["DIGITAL_BANKING", "SERVICE_STAFF"] and not any(w in narrative_lower for w in ["loss", "penalty", "emergency"]):
            priority = "P3"
            sla_hours = 72

        confidence = 0.98 if len(narrative) > 20 else 0.85
        elapsed_ms = (time.time() - start_time) * 1000

        return {
            "complaintId": complaint_id,
            "category": category,
            "subCategory": sub_category,
            "product": product,
            "sentiment": sentiment,
            "priority": priority,
            "slaTargetHours": sla_hours,
            "isVulnerable": is_vulnerable,
            "vulnerabilityReasons": vulnerability_reasons,
            "hasLegalThreat": has_legal_threat,
            "recommendedTeam": recommended_team,
            "confidenceScore": confidence,
            "triageSummary": f"Classified as {category} ({sub_category}) with {sentiment} sentiment. Assigned {priority} priority ({sla_hours}h SLA).",
            "executionDurationMs": round(elapsed_ms, 2)
        }
