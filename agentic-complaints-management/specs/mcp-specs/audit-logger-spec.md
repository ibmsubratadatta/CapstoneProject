# MCP Tool Specification: audit-logger

**Tool ID:** `audit-logger`  
**Protocol:** Model Context Protocol (MCP) JSON-RPC 2.0  
**Target:** Immutable Compliance Audit Trail  
**Version:** 1.0.0  

---

## 1. Description & Purpose
Records timestamped, cryptographic compliance events across the complaint lifecycle. Ensures complete traceability for internal audit, risk committee review, and FCA regulatory examination under DISP rules.

---

## 2. Input JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "AuditLoggerInput",
  "type": "object",
  "required": ["complaintId", "eventType", "actor", "actorType", "actionTaken", "payloadSnapshot"],
  "properties": {
    "complaintId": {"type": "string"},
    "eventType": {
      "type": "string",
      "enum": [
        "COMPLAINT_SUBMITTED",
        "TRIAGE_COMPLETED",
        "EVIDENCE_HARVESTED",
        "POLICY_EVALUATED",
        "DRAFT_GENERATED",
        "GUARDRAIL_TRIGGERED",
        "SUPERVISOR_DECISION",
        "CUSTOMER_DISPATCHED",
        "COMPLAINT_CLOSED"
      ]
    },
    "actor": {"type": "string"},
    "actorType": {"type": "string", "enum": ["AGENT", "SUPERVISOR", "SYSTEM", "CUSTOMER"]},
    "actionTaken": {"type": "string"},
    "payloadSnapshot": {"type": "object"}
  }
}
```

---

## 3. Output JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "AuditLoggerOutput",
  "type": "object",
  "required": ["status", "eventId", "complaintId", "timestamp", "integrityHash"],
  "properties": {
    "status": {"type": "string", "enum": ["RECORDED", "FAILED"]},
    "eventId": {"type": "string"},
    "complaintId": {"type": "string"},
    "timestamp": {"type": "string", "format": "date-time"},
    "integrityHash": {"type": "string", "description": "SHA-256 hash of previous block + current event"}
  }
}
```
