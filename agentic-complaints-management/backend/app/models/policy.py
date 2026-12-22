import datetime
from sqlalchemy import Column, String, Float, Boolean, DateTime, Text, JSON
from backend.app.core.database import Base

class PolicyDecisionModel(Base):
    __tablename__ = "policy_decisions"

    id = Column(String, primary_key=True, index=True)
    complaint_id = Column(String, index=True)
    liability_outcome = Column(String)  # FULL_BANK_LIABILITY, PARTIAL_LIABILITY, ZERO_LIABILITY, UNRESOLVED_DISPUTE
    liability_rationale = Column(Text)
    matched_policies = Column(JSON, nullable=True)
    fca_clauses_cited = Column(JSON, nullable=True)
    
    direct_loss = Column(Float, default=0.0)
    consequential_loss = Column(Float, default=0.0)
    distress_inconvenience = Column(Float, default=0.0)
    total_redress = Column(Float, default=0.0)
    
    requires_human_approval = Column(Boolean, default=False)
    approval_reasons = Column(JSON, nullable=True)
    confidence_score = Column(Float, default=1.0)
    policy_summary = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
