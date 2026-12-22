# MCP Tool Specification: context-broker-hybrid-query

**Tool ID:** `context-broker-hybrid-query`  
**Protocol:** Model Context Protocol (MCP) JSON-RPC 2.0  
**Target:** Context Studio Knowledge Engine & Ontology  
**Version:** 1.0.0  

---

## 1. Description & Purpose
Provides hybrid graph traversal and semantic vector retrieval against Clearview's Context Studio knowledge base, including the 20-entity JSON-LD ontology, FCA DISP regulatory rules, Consumer Duty principles, internal operational policies, and redress calculation formulas.

---

## 2. Input JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "ContextBrokerInput",
  "type": "object",
  "required": ["focusEntity", "naturalLanguagePrompt"],
  "properties": {
    "focusEntity": {
      "type": "string",
      "enum": ["crb:RegulatoryRule", "crb:InternalPolicy", "crb:VulnerabilityIndicator", "crb:Redress", "crb:ComplaintCategory"]
    },
    "naturalLanguagePrompt": {
      "type": "string"
    },
    "parameters": {
      "type": "object"
    }
  }
}
```

---

## 3. Output JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "ContextBrokerOutput",
  "type": "object",
  "required": ["status", "queryExecutionTimeMs", "matchedEntities", "reasoningSummary"],
  "properties": {
    "status": {"type": "string", "enum": ["SUCCESS", "NO_POLICY_MATCH", "QUERY_SYNTAX_ERROR"]},
    "queryExecutionTimeMs": {"type": "number"},
    "matchedEntities": {"type": "array", "items": {"type": "object"}},
    "reasoningSummary": {"type": "string"}
  }
}
```
