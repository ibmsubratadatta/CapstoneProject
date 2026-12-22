import datetime
from sqlalchemy import Column, String, DateTime, Text, JSON
from backend.app.core.database import Base

class AuditEventModel(Base):
    __tablename__ = "audit_events"

    id = Column(String, primary_key=True, index=True)
    complaint_id = Column(String, index=True)
    event_type = Column(String, index=True)
    actor = Column(String)
    actor_type = Column(String)  # AGENT, SUPERVISOR, SYSTEM, CUSTOMER
    action_taken = Column(Text)
    payload_snapshot = Column(JSON, nullable=True)
    integrity_hash = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
