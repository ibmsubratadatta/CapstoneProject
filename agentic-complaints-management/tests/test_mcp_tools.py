import pytest
from backend.app.core.database import SessionLocal
from mcp.mcp_server import ClearviewMCPServer

def test_mcp_secure_query_executor():
    db = SessionLocal()
    res = ClearviewMCPServer.call_tool(
        "secure-query-executor",
        {"queryType": "CUSTOMER_MASTER", "targetIdentifier": "CUST-10482"},
        db=db
    )
    db.close()
    assert res["status"] == "SUCCESS"
    assert res["records"][0]["fullName"] == "Eleanor Vance"

def test_mcp_context_broker():
    res = ClearviewMCPServer.call_tool(
        "context-broker-hybrid-query",
        {"focusEntity": "crb:InternalPolicy", "naturalLanguagePrompt": "Duplicate payment charge of £120 at Sainsbury"}
    )
    assert res["status"] == "SUCCESS"
    assert len(res["matchedEntities"]) >= 1

def test_mcp_notification_service_blocked_when_unapproved():
    res = ClearviewMCPServer.call_tool(
        "notification-service",
        {
            "complaintId": "CMP-TEST",
            "letterContent": "Your complaint has been resolved.",
            "requiresApproval": True,
            "isApproved": False
        }
    )
    assert res["status"] == "BLOCKED_APPROVAL_REQUIRED"
