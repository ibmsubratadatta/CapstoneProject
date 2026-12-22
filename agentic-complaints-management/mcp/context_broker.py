import time
from typing import Dict, Any, List

class ContextBrokerHybridQuery:
    """MCP Tool: context-broker-hybrid-query
    Performs hybrid graph & semantic retrieval against Clearview's Context Studio knowledge base.
    """

    POLICIES_KB = {
        "POL-PAY-01": {
            "policyId": "POL-PAY-01",
            "title": "Disputed Payments & Duplicate Debits Policy",
            "clauses": ["POL-PAY-01.1: Full refund for duplicate card/ledger debit", "POL-PAY-01.2: Overdraft fee reversal", "POL-PAY-01.3: £25 distress goodwill if account went negative"],
            "fcaReferences": ["FCA DISP 1.4.2R", "FCA DISP 1.5.1R (SRC Eligible)"],
            "redressGuidance": "Direct loss refund + fee waiver + £25 D&I"
        },
        "POL-ATM-02": {
            "policyId": "POL-ATM-02",
            "title": "ATM Cash Dispense Failure Policy",
            "clauses": ["POL-ATM-02.1: Full refund on switch sensor jam / cassette surplus", "POL-ATM-02.2: £15 travel & inconvenience compensation"],
            "fcaReferences": ["FCA DISP 1.4.2R", "FCA DISP 1.6.1R"],
            "redressGuidance": "Direct loss refund of un-dispensed cash + £15 D&I"
        },
        "POL-DIG-03": {
            "policyId": "POL-DIG-03",
            "title": "Digital Platform Outage & App Incident Policy",
            "clauses": ["POL-DIG-03.1: Reimbursement of 3rd-party late payment fees", "POL-DIG-03.2: £25-£50 distress compensation"],
            "fcaReferences": ["FCA Consumer Duty Outcome 4", "FCA DISP 1.4.2R"],
            "redressGuidance": "Consequential fee reimbursement + £35 D&I"
        },
        "POL-ACC-04": {
            "policyId": "POL-ACC-04",
            "title": "Fee Waivers & Overdraft Grace Periods Policy",
            "clauses": ["POL-ACC-04.1: First-time fee waiver up to £75.00 straight-through"],
            "fcaReferences": ["FCA CONC 8.3", "FCA Consumer Duty PRIN 2A"],
            "redressGuidance": "Full reversal of unarranged overdraft interest and fees"
        },
        "KB-CRB-RED-005": {
            "policyId": "KB-CRB-RED-005",
            "title": "Clearview Redress & Remediation Policy",
            "clauses": ["Section 3: £150.00 maximum autonomous AI straight-through authority", "Section 3.2: Mandatory supervisor sign-off for redress > £150.00"],
            "fcaReferences": ["FCA DISP 1.4.2R"],
            "redressGuidance": "Authority matrix enforcement"
        },
        "KB-CRB-VULN-006": {
            "policyId": "KB-CRB-VULN-006",
            "title": "Vulnerability Identification & Treatment Guidelines",
            "clauses": ["Section 3.1: Mandatory human supervisor approval hardstop for vulnerable complainants", "Section 3.2: Referral to Vulnerable Customer Care Unit (VCCU)"],
            "fcaReferences": ["FCA FG21/1 Guidance", "FCA Consumer Duty Principle 12"],
            "redressGuidance": "Empathetic communication + StepChange/Mind charity referral"
        }
    }

    @classmethod
    def execute(cls, focus_entity: str, natural_language_prompt: str, parameters: Dict[str, Any] = None) -> Dict[str, Any]:
        start_time = time.time()
        parameters = parameters or {}
        matched_entities: List[Dict[str, Any]] = []
        prompt_lower = (natural_language_prompt or "").lower()

        # Match relevant policy entities
        if "duplicate" in prompt_lower or "charged twice" in prompt_lower or "payment" in prompt_lower:
            matched_entities.append(cls.POLICIES_KB["POL-PAY-01"])
        if "atm" in prompt_lower or "cash" in prompt_lower or "dispense" in prompt_lower:
            matched_entities.append(cls.POLICIES_KB["POL-ATM-02"])
        if "app" in prompt_lower or "outage" in prompt_lower or "login" in prompt_lower:
            matched_entities.append(cls.POLICIES_KB["POL-DIG-03"])
        if "fee" in prompt_lower or "overdraft" in prompt_lower or "interest" in prompt_lower:
            matched_entities.append(cls.POLICIES_KB["POL-ACC-04"])
        
        # Redress policy is always attached for authority checks
        matched_entities.append(cls.POLICIES_KB["KB-CRB-RED-005"])

        # Check vulnerability guidelines
        if parameters.get("isVulnerable") or "vulnerable" in prompt_lower or "chemo" in prompt_lower or "hospital" in prompt_lower or "pension" in prompt_lower or "bereaved" in prompt_lower:
            matched_entities.append(cls.POLICIES_KB["KB-CRB-VULN-006"])

        elapsed_ms = (time.time() - start_time) * 1000

        return {
            "status": "SUCCESS" if matched_entities else "NO_POLICY_MATCH",
            "queryExecutionTimeMs": round(elapsed_ms, 2),
            "matchedEntities": matched_entities,
            "reasoningSummary": f"Retrieved {len(matched_entities)} grounded Context Studio policy entities matching query parameters."
        }
