import datetime
import uuid
from typing import Dict, Any

class NotificationService:
    """MCP Tool: notification-service
    Dispatches customer resolution communications.
    """

    @staticmethod
    def dispatch(complaint_id: str, channel: str, recipient: str, letter_content: str, is_summary_resolution: bool, requires_approval: bool = False, is_approved: bool = False) -> Dict[str, Any]:
        if requires_approval and not is_approved:
            return {
                "status": "BLOCKED_APPROVAL_REQUIRED",
                "dispatchId": None,
                "complaintId": complaint_id,
                "channel": channel,
                "error": "Notification dispatch blocked: Mandatory human supervisor approval is required before sending."
            }

        dispatch_id = f"NOTIF-{uuid.uuid4().hex[:8].upper()}"
        tracking_ref = f"TRK-{uuid.uuid4().hex[:10].upper()}"

        return {
            "status": "DELIVERED",
            "dispatchId": dispatch_id,
            "complaintId": complaint_id,
            "channel": channel,
            "recipient": recipient,
            "isSummaryResolution": is_summary_resolution,
            "trackingReference": tracking_ref,
            "dispatchedAt": datetime.datetime.utcnow().isoformat()
        }
