import pytest
from backend.app.core.database import SessionLocal
from backend.app.models.complaint import ComplaintModel
from orchestration.coordinator import MasterOrchestrator

def test_all_five_demo_scenarios():
    db = SessionLocal()
    orchestrator = MasterOrchestrator()

    # Case 1: Duplicate Charges
    c1 = db.query(ComplaintModel).filter(ComplaintModel.id == "CMP-DEMO-001").first()
    res1 = orchestrator.execute_pipeline(db, c1)
    assert res1["overallStatus"] == "RESOLVED"
    assert res1["requiresHumanApproval"] is False
    assert c1.category == "PAYMENTS"
    assert c1.recommended_redress == 145.00

    # Case 2: ATM Failure
    c2 = db.query(ComplaintModel).filter(ComplaintModel.id == "CMP-DEMO-002").first()
    res2 = orchestrator.execute_pipeline(db, c2)
    assert res2["overallStatus"] == "PENDING_APPROVAL"
    assert res2["requiresHumanApproval"] is True
    assert c2.recommended_redress == 265.00

    # Case 3: Vulnerable Customer
    c3 = db.query(ComplaintModel).filter(ComplaintModel.id == "CMP-DEMO-003").first()
    res3 = orchestrator.execute_pipeline(db, c3)
    assert res3["overallStatus"] == "PENDING_APPROVAL"
    assert res3["requiresHumanApproval"] is True
    assert c3.is_vulnerable is True
    assert c3.priority == "P1"

    # Case 4: High Redress
    c4 = db.query(ComplaintModel).filter(ComplaintModel.id == "CMP-DEMO-004").first()
    res4 = orchestrator.execute_pipeline(db, c4)
    assert res4["overallStatus"] == "PENDING_APPROVAL"
    assert res4["requiresHumanApproval"] is True
    assert c4.recommended_redress == 1650.00

    # Case 5: Legal Threat & Day 51 SLA
    c5 = db.query(ComplaintModel).filter(ComplaintModel.id == "CMP-DEMO-005").first()
    res5 = orchestrator.execute_pipeline(db, c5)
    assert res5["overallStatus"] == "PENDING_APPROVAL"
    assert res5["requiresHumanApproval"] is True
    assert c5.priority == "P1"
    assert c5.legal_threat_flag is True

    db.close()
