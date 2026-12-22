from typing import Optional, List, Any, Dict
from pydantic import BaseModel
from datetime import datetime

class ComplaintSubmitRequest(BaseModel):
    customerId: str
    channel: str = "MOBILE_APP"
    narrative: str
    accountNumber: Optional[str] = None
    claimedDetrimentGbp: Optional[float] = 0.0

class ComplaintResponse(BaseModel):
    id: str
    reference_number: str
    customer_id: str
    channel: str
    narrative: str
    category: Optional[str] = None
    sub_category: Optional[str] = None
    product: Optional[str] = None
    sentiment: Optional[str] = None
    priority: Optional[str] = None
    is_vulnerable: bool = False
    vulnerability_reasons: Optional[List[str]] = []
    assigned_team: Optional[str] = None
    status: str
    sla_target_hours: int = 24
    target_resolution_date: Optional[datetime] = None
    statutory_deadline_date: Optional[datetime] = None
    claimed_detriment: float = 0.0
    recommended_redress: float = 0.0
    approved_redress: Optional[float] = None
    requires_human_approval: bool = False
    approval_reasons: Optional[List[str]] = []
    legal_threat_flag: bool = False
    confidence_score: float = 1.0
    resolution_type: Optional[str] = None
    customer_letter_text: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    resolved_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class ComplaintDetailResponse(ComplaintResponse):
    evidence: Optional[Dict[str, Any]] = None
    policyDecision: Optional[Dict[str, Any]] = None
    approvals: Optional[List[Dict[str, Any]]] = []
    auditEvents: Optional[List[Dict[str, Any]]] = []
