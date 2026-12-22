from typing import List, Dict, Any
from pydantic import BaseModel

class KPISummaryResponse(BaseModel):
    totalComplaints: int
    newComplaints: int
    underInvestigation: int
    pendingApprovals: int
    resolvedComplaints: int
    closedComplaints: int
    p1PriorityCount: int
    vulnerableCount: int
    slaBreachRiskCount: int
    avgResolutionTimeHours: float
    straightThroughProcessingRate: float
    categoryDistribution: Dict[str, int]
    priorityDistribution: Dict[str, int]

class AgentStepTelemetry(BaseModel):
    agentName: str
    status: str
    durationMs: float
    confidenceScore: float
    inputData: Dict[str, Any]
    outputData: Dict[str, Any]
    knowledgeCitations: List[str]
    mcpToolsInvoked: List[str]

class ExecutionTraceResponse(BaseModel):
    complaintId: str
    overallStatus: str
    totalDurationMs: float
    guardrailsTriggered: Dict[str, bool]
    steps: List[AgentStepTelemetry]
