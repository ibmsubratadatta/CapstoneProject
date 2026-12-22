from enum import Enum
from typing import Set

class ComplaintState(str, Enum):
    NEW = "NEW"
    TRIAGED = "TRIAGED"
    EVIDENCE_GATHERED = "EVIDENCE_GATHERED"
    POLICY_EVALUATED = "POLICY_EVALUATED"
    DRAFTED = "DRAFTED"
    PENDING_APPROVAL = "PENDING_APPROVAL"
    ESCALATED = "ESCALATED"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"

class ComplaintStateMachine:
    """Finite State Machine enforcing valid complaint lifecycle transitions."""

    VALID_TRANSITIONS = {
        ComplaintState.NEW: {ComplaintState.TRIAGED, ComplaintState.ESCALATED},
        ComplaintState.TRIAGED: {ComplaintState.EVIDENCE_GATHERED, ComplaintState.ESCALATED},
        ComplaintState.EVIDENCE_GATHERED: {ComplaintState.POLICY_EVALUATED, ComplaintState.ESCALATED},
        ComplaintState.POLICY_EVALUATED: {ComplaintState.DRAFTED, ComplaintState.PENDING_APPROVAL, ComplaintState.ESCALATED},
        ComplaintState.DRAFTED: {ComplaintState.PENDING_APPROVAL, ComplaintState.RESOLVED, ComplaintState.ESCALATED},
        ComplaintState.PENDING_APPROVAL: {ComplaintState.RESOLVED, ComplaintState.EVIDENCE_GATHERED, ComplaintState.ESCALATED, ComplaintState.CLOSED},
        ComplaintState.ESCALATED: {ComplaintState.RESOLVED, ComplaintState.CLOSED},
        ComplaintState.RESOLVED: {ComplaintState.CLOSED},
        ComplaintState.CLOSED: set()
    }

    @classmethod
    def can_transition(cls, from_state: ComplaintState, to_state: ComplaintState) -> bool:
        allowed: Set[ComplaintState] = cls.VALID_TRANSITIONS.get(from_state, set())
        return to_state in allowed

    @classmethod
    def validate_transition(cls, from_state: ComplaintState, to_state: ComplaintState):
        if not cls.can_transition(from_state, to_state):
            raise ValueError(f"Invalid State Transition: Cannot move complaint from {from_state} to {to_state}")
