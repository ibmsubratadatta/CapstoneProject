import datetime
from sqlalchemy import Column, String, Float, DateTime, Text
from backend.app.core.database import Base

class ApprovalDecisionModel(Base):
    __tablename__ = "approval_decisions"

    id = Column(String, primary_key=True, index=True)
    complaint_id = Column(String, index=True)
    decision = Column(String)  # APPROVE, REJECT, OVERRIDE_REDRESS, REQUEST_EVIDENCE, ESCALATE
    approver_user_id = Column(String)
    approver_role = Column(String)
    justification = Column(Text)
    original_redress = Column(Float, nullable=True)
    adjusted_redress = Column(Float, nullable=True)
    decided_at = Column(DateTime, default=datetime.datetime.utcnow)
