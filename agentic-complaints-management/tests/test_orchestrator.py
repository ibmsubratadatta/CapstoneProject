import pytest
from orchestration.state_machine import ComplaintState, ComplaintStateMachine
from orchestration.guardrails import DeterministicGuardrailEngine

def test_state_machine_valid_transitions():
    assert ComplaintStateMachine.can_transition(ComplaintState.NEW, ComplaintState.TRIAGED) is True
    assert ComplaintStateMachine.can_transition(ComplaintState.TRIAGED, ComplaintState.EVIDENCE_GATHERED) is True
    assert ComplaintStateMachine.can_transition(ComplaintState.POLICY_EVALUATED, ComplaintState.DRAFTED) is True
    assert ComplaintStateMachine.can_transition(ComplaintState.DRAFTED, ComplaintState.RESOLVED) is True
    assert ComplaintStateMachine.can_transition(ComplaintState.DRAFTED, ComplaintState.PENDING_APPROVAL) is True

def test_guardrails_high_redress():
    triage = {"isVulnerable": False, "hasLegalThreat": False}
    policy = {"redressBreakdown": {"totalRedress": 250.00}, "confidenceScore": 0.98}
    req, reasons, flags = DeterministicGuardrailEngine.evaluate(triage, policy)
    assert req is True
    assert flags["redressThresholdExceeded"] is True

def test_guardrails_vulnerable():
    triage = {"isVulnerable": True, "hasLegalThreat": False}
    policy = {"redressBreakdown": {"totalRedress": 50.00}, "confidenceScore": 0.98}
    req, reasons, flags = DeterministicGuardrailEngine.evaluate(triage, policy)
    assert req is True
    assert flags["vulnerabilityTriggered"] is True
