from typing import Dict, Any
from sqlalchemy.orm import Session
from mcp.secure_query_executor import SecureQueryExecutor
from mcp.context_broker import ContextBrokerHybridQuery
from mcp.notification_service import NotificationService
from mcp.audit_logger import AuditLogger

class ClearviewMCPServer:
    """Master Model Context Protocol Server dispatching JSON-RPC requests to registered tools."""

    @staticmethod
    def call_tool(tool_name: str, arguments: Dict[str, Any], db: Session = None) -> Dict[str, Any]:
        if tool_name == "secure-query-executor":
            if not db:
                raise ValueError("Database session required for secure-query-executor")
            return SecureQueryExecutor.execute(
                db=db,
                query_type=arguments.get("queryType"),
                target_identifier=arguments.get("targetIdentifier"),
                filters=arguments.get("filters")
            )
        elif tool_name == "context-broker-hybrid-query":
            return ContextBrokerHybridQuery.execute(
                focus_entity=arguments.get("focusEntity"),
                natural_language_prompt=arguments.get("naturalLanguagePrompt"),
                parameters=arguments.get("parameters")
            )
        elif tool_name == "notification-service":
            return NotificationService.dispatch(
                complaint_id=arguments.get("complaintId"),
                channel=arguments.get("channel", "EMAIL"),
                recipient=arguments.get("recipient", "customer@clearview.bank"),
                letter_content=arguments.get("letterContent", ""),
                is_summary_resolution=arguments.get("isSummaryResolution", False),
                requires_approval=arguments.get("requiresApproval", False),
                is_approved=arguments.get("isApproved", False)
            )
        elif tool_name == "audit-logger":
            if not db:
                raise ValueError("Database session required for audit-logger")
            return AuditLogger.log_event(
                db=db,
                complaint_id=arguments.get("complaintId"),
                event_type=arguments.get("eventType"),
                actor=arguments.get("actor"),
                actor_type=arguments.get("actorType"),
                action_taken=arguments.get("actionTaken"),
                payload_snapshot=arguments.get("payloadSnapshot")
            )
        else:
            raise ValueError(f"Unknown MCP Tool: {tool_name}")
