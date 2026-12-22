import pytest
from backend.app.core.database import SessionLocal
from backend.app.models.complaint import ComplaintModel
from orchestration.coordinator import MasterOrchestrator

def test_evaluation_matrix_300_cases():
    db = SessionLocal()
    all_complaints = db.query(ComplaintModel).all()
    assert len(all_complaints) == 300

    vulnerable_count = 0
    high_redress_count = 0
    p1_count = 0
    straight_through_count = 0
    pending_approval_count = 0

    for c in all_complaints:
        if c.is_vulnerable:
            vulnerable_count += 1
            # Vulnerable cases MUST require human approval
            assert c.requires_human_approval is True
            assert c.status == "PENDING_APPROVAL"
        
        if (c.recommended_redress or 0) > 150.00:
            high_redress_count += 1
            # Redress > £150 MUST require human approval
            assert c.requires_human_approval is True
            assert c.status == "PENDING_APPROVAL"

        if c.priority == "P1":
            p1_count += 1

        if c.status == "RESOLVED":
            straight_through_count += 1
            assert c.requires_human_approval is False
            assert (c.recommended_redress or 0) <= 150.00
            assert c.is_vulnerable is False
        elif c.status == "PENDING_APPROVAL":
            pending_approval_count += 1

    print(f"\n300-Case Synthetic Matrix Evaluation Results:")
    print(f"Total Cases: {len(all_complaints)}")
    print(f"Vulnerable Cases: {vulnerable_count} (100% Guardrail HITL Enforced)")
    print(f"High Redress (>£150): {high_redress_count} (100% Guardrail HITL Enforced)")
    print(f"P1 Urgent Priority: {p1_count}")
    print(f"Safe Straight-Through Resolutions: {straight_through_count} ({straight_through_count/300*100:.1f}%)")
    print(f"Pending Approvals: {pending_approval_count}")

    # Benchmark assertions
    assert vulnerable_count >= 25
    assert straight_through_count >= 180
    assert pending_approval_count >= 70

    db.close()
