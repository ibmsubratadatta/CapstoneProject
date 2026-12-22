# MCP Tool Specification: notification-service

**Tool ID:** `notification-service`  
**Protocol:** Model Context Protocol (MCP) JSON-RPC 2.0  
**Target:** Customer Omnichannel Dispatch Gateway  
**Version:** 1.0.0  

---

## 1. Description & Purpose
Dispatches approved resolution communications (Summary Resolution Communications, Final Response Letters, Holding Letters) to customers across mobile app push, secure email, SMS, or postal print queues. Strictly rejects unapproved letters where `requiresSupervisorSignoff: true`.

---

## 2. Input JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "NotificationServiceInput",
  "type": "object",
  "required": ["complaintId", "channel", "recipient", "letterContent", "isSummaryResolution"],
  "properties": {
    "complaintId": {"type": "string"},
    "channel": {"type": "string", "enum": ["EMAIL", "SMS", "MOBILE_PUSH", "POSTAL"]},
    "recipient": {"type": "string"},
    "letterContent": {"type": "string"},
    "isSummaryResolution": {"type": "boolean"},
    "fosLeafletAttached": {"type": "boolean"},
    "supervisorApprovalId": {"type": "string"}
  }
}
```

---

## 3. Output JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "NotificationServiceOutput",
  "type": "object",
  "required": ["status", "dispatchId", "complaintId", "channel", "dispatchedAt", "trackingReference"],
  "properties": {
    "status": {"type": "string", "enum": ["DELIVERED", "QUEUED", "BLOCKED_APPROVAL_REQUIRED", "FAILED"]},
    "dispatchId": {"type": "string"},
    "complaintId": {"type": "string"},
    "channel": {"type": "string"},
    "dispatchedAt": {"type": "string", "format": "date-time"},
    "trackingReference": {"type": "string"}
  }
}
```
