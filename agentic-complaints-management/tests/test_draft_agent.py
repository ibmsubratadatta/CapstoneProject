import pytest
from agents.draft.draft_agent import DraftAgent

def test_draft_src_letter_and_fos_rights():
    agent = DraftAgent()
    input_data = {
        "complaintId": "TEST-DRF-01",
        "referenceNumber": "CRB-2026-00001",
        "triage": {"priority": "P2", "isVulnerable": False},
        "evidence": {"customerProfile": {"fullName": "Eleanor Vance"}},
        "policy": {
            "liabilityRationale": "Duplicate debit confirmed.",
            "requiresHumanApproval": False,
            "redressBreakdown": {"totalRedress": 145.0, "directLoss": 120.0, "consequentialLoss": 0.0, "distressAndInconvenience": 25.0}
        }
    }
    output = agent.run(input_data)
    assert output["resolutionType"] == "SUMMARY_RESOLUTION_COMMUNICATION"
    assert output["fosRightsIncluded"] is True
    assert "Financial Ombudsman Service" in output["customerLetter"]["fullLetterText"]
    assert "Dear Eleanor Vance," in output["customerLetter"]["salutation"]
