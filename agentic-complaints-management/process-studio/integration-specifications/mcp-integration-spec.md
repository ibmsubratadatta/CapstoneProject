# Process Studio: Model Context Protocol (MCP) Integration Specification

**Document Reference:** `MCP-CRB-SPEC-001`  
**Protocol Version:** MCP JSON-RPC 2.0  
**Transport:** Stdio / Local Pipe / Asynchronous Subprocess  
**Last Updated:** 2026-12-09  

---

## 1. Registered MCP Tools Overview

Clearview Retail Bank implements 4 secure MCP tools providing standard protocol access to backend services and knowledge stores:

```
+----------------------------------------------------------------------------------------------------+
|                                    MODEL CONTEXT PROTOCOL (MCP)                                    |
+------------------------------+------------------------------+--------------------------------------+
| 1. secure-query-executor     | 2. context-broker-hybrid     | 3. notification-service              |
| Core accounts, ledger, card  | Context Studio ontology,     | Omnichannel customer letter          |
| disputes, CRM interaction log| FCA DISP rules & bank policy | dispatch & SMS notifications         |
+------------------------------+------------------------------+--------------------------------------+
| 4. audit-logger                                                                                    |
| Cryptographically secured compliance audit trail and regulatory logging                           |
+----------------------------------------------------------------------------------------------------+
```

---

## 2. Tool Interfaces & Payloads

### Tool 1: `secure-query-executor`
* **Purpose:** Safely retrieve customer core records, transactions, ATM journals, and dispute logs with mandatory parameter validation.
* **Input Schema:**
  ```json
  {
    "type": "object",
    "required": ["queryType", "targetIdentifier"],
    "properties": {
      "queryType": {"type": "string", "enum": ["CUSTOMER_MASTER", "TRANSACTION_HISTORY", "ATM_SWITCH_LOG", "CARD_DISPUTE_RECORD", "CRM_INTERACTION_HISTORY"]},
      "targetIdentifier": {"type": "string"},
      "filters": {"type": "object"}
    }
  }
  ```

### Tool 2: `context-broker-hybrid-query`
* **Purpose:** Execute hybrid graph + vector queries against Context Studio ontology for FCA rules, Consumer Duty principles, and bank policies.
* **Input Schema:**
  ```json
  {
    "type": "object",
    "required": ["focusEntity", "naturalLanguagePrompt"],
    "properties": {
      "focusEntity": {"type": "string", "enum": ["crb:RegulatoryRule", "crb:InternalPolicy", "crb:VulnerabilityIndicator", "crb:Redress"]},
      "naturalLanguagePrompt": {"type": "string"},
      "parameters": {"type": "object"}
    }
  }
  ```

### Tool 3: `notification-service`
* **Purpose:** Dispatch customer communications (email, SMS, letter generation) with audit tracking.
* **Input Schema:**
  ```json
  {
    "type": "object",
    "required": ["complaintId", "channel", "recipient", "letterContent", "isSummaryResolution"],
    "properties": {
      "complaintId": {"type": "string"},
      "channel": {"type": "string", "enum": ["EMAIL", "SMS", "IN_APP_SECURE", "POSTAL"]},
      "recipient": {"type": "string"},
      "letterContent": {"type": "string"},
      "isSummaryResolution": {"type": "boolean"}
    }
  }
  ```

### Tool 4: `audit-logger`
* **Purpose:** Append immutable chronological compliance audit events.
* **Input Schema:**
  ```json
  {
    "type": "object",
    "required": ["complaintId", "eventType", "actor", "actorType", "actionTaken", "payloadSnapshot"],
    "properties": {
      "complaintId": {"type": "string"},
      "eventType": {"type": "string"},
      "actor": {"type": "string"},
      "actorType": {"type": "string", "enum": ["AGENT", "SUPERVISOR", "SYSTEM", "CUSTOMER"]},
      "actionTaken": {"type": "string"},
      "payloadSnapshot": {"type": "object"}
    }
  }
  ```
