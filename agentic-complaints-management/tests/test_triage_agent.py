import pytest
from agents.triage.triage_agent import TriageAgent

def test_triage_duplicate_charge():
    agent = TriageAgent()
    input_data = {
        "complaintId": "TEST-01",
        "narrative": "I was charged twice £120 for Sainsbury's on my current account statement.",
        "channel": "MOBILE_APP"
    }
    output = agent.run(input_data)
    assert output["category"] == "PAYMENTS"
    assert output["priority"] == "P2"
    assert output["slaTargetHours"] == 24
    assert output["isVulnerable"] is False

def test_triage_vulnerable_health():
    agent = TriageAgent()
    input_data = {
        "complaintId": "TEST-02",
        "narrative": "I am 74 and currently in hospital having chemotherapy treatment. My pension is blocked.",
        "channel": "BRANCH"
    }
    output = agent.run(input_data)
    assert output["isVulnerable"] is True
    assert output["priority"] == "P1"
    assert output["slaTargetHours"] == 4
    assert "VCCU" in output["recommendedTeam"]

def test_triage_legal_threat():
    agent = TriageAgent()
    input_data = {
        "complaintId": "TEST-03",
        "narrative": "My solicitor will file court proceedings and contact the Financial Ombudsman Service.",
        "channel": "EMAIL"
    }
    output = agent.run(input_data)
    assert output["hasLegalThreat"] is True
    assert output["priority"] == "P1"
