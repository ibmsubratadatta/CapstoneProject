import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Clearview Retail Bank - Agentic Complaints Management"
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./clearview_complaints.db")
    MAX_STRAIGHT_THROUGH_REDRESS: float = 150.00
    CONFIDENCE_THRESHOLD: float = 0.90
    FCA_STATUTORY_DAYS: int = 56
    SUMMARY_RESOLUTION_DAYS: int = 3
    
    # SLA Hours
    SLA_P1_HOURS: int = 4
    SLA_P2_HOURS: int = 24
    SLA_P3_HOURS: int = 72

    class Config:
        case_sensitive = True

settings = Settings()
