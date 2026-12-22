import pytest
from backend.app.core.database import SessionLocal
from agents.evidence.evidence_agent import EvidenceAgent

def test_evidence_harvesting():
    db = SessionLocal()
    agent = EvidenceAgent()
    input_data = {
        "complaintId": "TEST-EV-01",
        "customerId": "CUST-10482",
        "accountNumber": "ACC-5829104",
        "narrative": "Two duplicate charges of £120 at Sainsbury's",
        "triage": {"category": "PAYMENTS"}
    }
    output = agent.run(input_data, db=db)
    db.close()

    assert output["customerId"] == "CUST-10482"
    assert output["customerProfile"]["fullName"] == "Eleanor Vance"
    assert len(output["relevantTransactions"]) >= 1
    assert output["integrityHash"].startswith("sha256:")
