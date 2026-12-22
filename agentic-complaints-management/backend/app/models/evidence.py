import datetime
from sqlalchemy import Column, String, DateTime, Text, JSON, Boolean
from backend.app.core.database import Base

class EvidenceRecordModel(Base):
    __tablename__ = "evidence_records"

    id = Column(String, primary_key=True, index=True)
    complaint_id = Column(String, index=True)
    customer_id = Column(String)
    customer_profile = Column(JSON, nullable=True)
    account_details = Column(JSON, nullable=True)
    relevant_transactions = Column(JSON, nullable=True)
    dispute_records = Column(JSON, nullable=True)
    crm_interactions = Column(JSON, nullable=True)
    evidence_gaps = Column(JSON, nullable=True)
    integrity_hash = Column(String)
    evidence_summary = Column(Text, nullable=True)
    harvested_at = Column(DateTime, default=datetime.datetime.utcnow)
