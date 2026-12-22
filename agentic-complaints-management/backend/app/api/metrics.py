from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.schemas.metrics import KPISummaryResponse
from backend.app.services.metrics_service import MetricsService

router = APIRouter()

@router.get("/kpi-summary", response_model=KPISummaryResponse)
def get_kpi_summary(db: Session = Depends(get_db)):
    """Retrieve aggregate operational KPIs and SLA telemetry."""
    return MetricsService.get_kpi_summary(db)
