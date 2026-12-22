from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class ApprovalRequest(BaseModel):
    decision: str  # APPROVE, REJECT, OVERRIDE_REDRESS, REQUEST_EVIDENCE, ESCALATE
    approverUserId: str = "SUP-7701"
    approverRole: str = "Senior Complaints Supervisor"
    justification: str
    adjustedRedress: Optional[float] = None

class ApprovalResponse(BaseModel):
    id: str
    complaint_id: str
    decision: str
    approver_user_id: str
    approver_role: str
    justification: str
    original_redress: Optional[float] = None
    adjusted_redress: Optional[float] = None
    decided_at: datetime

    class Config:
        from_attributes = True
