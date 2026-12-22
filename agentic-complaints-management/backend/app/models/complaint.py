import datetime
from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime, Text, JSON
from backend.app.core.database import Base

class ComplaintModel(Base):
    __tablename__ = "complaints"

    id = Column(String, primary_key=True, index=True)
    reference_number = Column(String, unique=True, index=True)
    customer_id = Column(String, index=True)
    channel = Column(String)  # MOBILE_APP, BRANCH, CALL_CENTRE, EMAIL, SOCIAL_MEDIA
    narrative = Column(Text)
    
    # Triage outputs
    category = Column(String, nullable=True)  # PAYMENTS, CARD_SERVICES, ACCOUNTS_FEES, etc.
    sub_category = Column(String, nullable=True)
    product = Column(String, nullable=True)
    sentiment = Column(String, nullable=True)
    priority = Column(String, nullable=True)  # P1, P2, P3
    is_vulnerable = Column(Boolean, default=False)
    vulnerability_reasons = Column(JSON, nullable=True)
    assigned_team = Column(String, nullable=True)
    
    # Status & SLAs
    status = Column(String, default="NEW", index=True)  # NEW, TRIAGED, INVESTIGATING, PENDING_APPROVAL, ESCALATED, RESOLVED, CLOSED
    sla_target_hours = Column(Integer, default=24)
    target_resolution_date = Column(DateTime, nullable=True)
    statutory_deadline_date = Column(DateTime, nullable=True)
    
    # Financial detriment & redress
    claimed_detriment = Column(Float, default=0.0)
    recommended_redress = Column(Float, default=0.0)
    approved_redress = Column(Float, nullable=True)
    
    # Guardrails & approval
    requires_human_approval = Column(Boolean, default=False)
    approval_reasons = Column(JSON, nullable=True)
    legal_threat_flag = Column(Boolean, default=False)
    
    # Confidence & resolution
    confidence_score = Column(Float, default=1.0)
    resolution_type = Column(String, nullable=True)  # SRC, FRL, HOLDING
    customer_letter_text = Column(Text, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)
