import pytest
from agents.policy.policy_agent import PolicyAgent

def test_policy_duplicate_payment_straight_through():
    agent = PolicyAgent()
    input_data = {
        "complaintId": "TEST-POL-01",
        "narrative": "Duplicate charges of £120 at Sainsbury's",
        "claimedDetrimentGbp": 120.00,
        "triage": {"category": "PAYMENTS", "isVulnerable": False, "hasLegalThreat": False},
        "evidence": {}
    }
    output = agent.run(input_data)
    assert output["liabilityOutcome"] == "FULL_BANK_LIABILITY"
    assert output["redressBreakdown"]["totalRedress"] == 145.00  # £120 + £25 D&I
    assert output["requiresHumanApproval"] is False  # <= £150 and not vulnerable

def test_policy_high_redress_approval_gate():
    agent = PolicyAgent()
    input_data = {
        "complaintId": "TEST-POL-02",
        "narrative": "ATM cash dispense failure for £250",
        "claimedDetrimentGbp": 250.00,
        "triage": {"category": "CARD_SERVICES", "isVulnerable": False, "hasLegalThreat": False},
        "evidence": {}
    }
    output = agent.run(input_data)
    assert output["redressBreakdown"]["totalRedress"] == 265.00  # £250 + £15 travel
    assert output["requiresHumanApproval"] is True  # > £150 cap
