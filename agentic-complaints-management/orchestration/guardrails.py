from typing import Dict, Any, List, Tuple

class DeterministicGuardrailEngine:
    """Evaluates non-negotiable business and regulatory hard stops in backend code."""

    MAX_STRAIGHT_THROUGH_REDRESS = 150.00
    MIN_CONFIDENCE_THRESHOLD = 0.90

    @classmethod
    def evaluate(cls, triage_data: Dict[str, Any], policy_data: Dict[str, Any]) -> Tuple[bool, List[str], Dict[str, bool]]:
        reasons: List[str] = []
        flags = {
            "vulnerabilityTriggered": False,
            "redressThresholdExceeded": False,
            "legalThreatEscalated": False,
            "lowConfidenceTriggered": False
        }

        # Guardrail 1: Vulnerable Customer Protection (FCA FG21/1)
        if triage_data.get("isVulnerable"):
            flags["vulnerabilityTriggered"] = True
            reasons.append("VULNERABLE_CUSTOMER_PROTECTION: Customer exhibits vulnerability drivers. Mandatory supervisor review required.")

        # Guardrail 2: Redress Exceeding £150.00 (KB-CRB-RED-005)
        redress_total = policy_data.get("redressBreakdown", {}).get("totalRedress", 0.0)
        if redress_total > cls.MAX_STRAIGHT_THROUGH_REDRESS:
            flags["redressThresholdExceeded"] = True
            reasons.append(f"HIGH_REDRESS_APPROVAL_GATE: Recommended redress of £{redress_total:.2f} exceeds £{cls.MAX_STRAIGHT_THROUGH_REDRESS:.2f} threshold.")

        # Guardrail 3: Legal & Statutory Threat Escalation
        if triage_data.get("hasLegalThreat"):
            flags["legalThreatEscalated"] = True
            reasons.append("LEGAL_AND_STATUTORY_RISK: Threat of solicitor, court, or Ombudsman escalation detected.")

        # Guardrail 4: Low Machine Confidence Threshold (<90%)
        confidence = policy_data.get("confidenceScore", 1.0)
        if confidence < cls.MIN_CONFIDENCE_THRESHOLD:
            flags["lowConfidenceTriggered"] = True
            reasons.append(f"LOW_CONFIDENCE_THRESHOLD: Assessment confidence {confidence:.2f} is below {cls.MIN_CONFIDENCE_THRESHOLD:.2f}.")

        requires_human_approval = any(flags.values())
        return requires_human_approval, reasons, flags
