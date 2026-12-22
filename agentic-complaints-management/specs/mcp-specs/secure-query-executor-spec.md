# MCP Tool Specification: secure-query-executor

**Tool ID:** `secure-query-executor`  
**Protocol:** Model Context Protocol (MCP) JSON-RPC 2.0  
**Security Level:** Read-Only Masked Core Banking Gateway  
**Version:** 1.0.0  

---

## 1. Description & Purpose
Executes parameterized queries against Clearview Retail Bank's mock core banking database, transaction ledger, ATM switch logs, card dispute system, and CRM interaction history. Prevents SQL injection and unauthorized data access through strict schema validation and parameter binding.

---

## 2. Input JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SecureQueryExecutorInput",
  "type": "object",
  "required": ["queryType", "targetIdentifier"],
  "properties": {
    "queryType": {
      "type": "string",
      "enum": [
        "CUSTOMER_MASTER",
        "ACCOUNT_SUMMARY",
        "TRANSACTION_HISTORY",
        "ATM_SWITCH_LOG",
        "CARD_DISPUTE_RECORD",
        "CRM_INTERACTION_HISTORY"
      ]
    },
    "targetIdentifier": {
      "type": "string",
      "description": "Customer ID, Account Number, Card Last 4, or ATM ID"
    },
    "filters": {
      "type": "object",
      "properties": {
        "fromDate": {"type": "string", "format": "date"},
        "toDate": {"type": "string", "format": "date"},
        "minAmount": {"type": "number"},
        "maxAmount": {"type": "number"},
        "merchantName": {"type": "string"}
      }
    }
  }
}
```

---

## 3. Output JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "SecureQueryExecutorOutput",
  "type": "object",
  "required": ["status", "queryType", "targetIdentifier", "recordCount", "records", "executionTimeMs", "dataIntegrityHash"],
  "properties": {
    "status": {"type": "string", "enum": ["SUCCESS", "NO_RECORDS_FOUND", "INVALID_QUERY_ERROR"]},
    "queryType": {"type": "string"},
    "targetIdentifier": {"type": "string"},
    "recordCount": {"type": "integer"},
    "records": {"type": "array", "items": {"type": "object"}},
    "executionTimeMs": {"type": "number"},
    "dataIntegrityHash": {"type": "string"}
  }
}
```
