# Context Studio: Hybrid Query Examples & Validation Evidence

**Document ID:** `KB-CRB-QRY-007`  
**Engine:** Context Studio Hybrid Knowledge Engine (Graph + Semantic Embeddings)  
**Ontology Reference:** `complaints-ontology.jsonld`  
**Last Updated:** 2026-12-09  

---

## 1. Hybrid Query 1: FCA DISP Approaching Final Response Deadline

### Objective
Identify applicable FCA DISP requirements and escalation protocols for an unresolved complaint approaching its 8-week statutory final response deadline.

### Query Input Payload
```json
{
  "queryType": "HYBRID_SEMANTIC_GRAPH",
  "focusEntity": "crb:Complaint",
  "parameters": {
    "elapsedDays": 50,
    "currentStatus": "UNDER_INVESTIGATION",
    "fcaStatutoryLimitDays": 56
  },
  "naturalLanguagePrompt": "What are the mandatory FCA DISP requirements when an active complaint is at day 50 of the 8-week statutory window?"
}
```

### Knowledge Graph Traversal & Query Output
```json
{
  "status": "SUCCESS",
  "queryExecutionTimeMs": 42,
  "matchedEntities": [
    {
      "entityId": "crb:RegulatoryRule_DISP_1_6_1R",
      "type": "crb:RegulatoryRule",
      "clause": "FCA DISP 1.6.1R",
      "ruleTitle": "Final Response Letter Statutory 8-Week Limit",
      "statutoryDays": 56,
      "mandatoryActions": [
        "Issue comprehensive Final Response Letter (FRL) before Day 56 or send DISP 1.6.2R Holding Response",
        "Include formal notification of 6-month Financial Ombudsman Service (FOS) referral rights",
        "Enclose official FOS explanatory consumer leaflet"
      ]
    },
    {
      "entityId": "crb:SLA_P1_Escalation",
      "type": "crb:SLA",
      "action": "Immediate Priority Escalation to P1",
      "targetDepartment": "Executive Complaints & Legal Liaison",
      "slaWarningHours": 24
    }
  ],
  "reasoningSummary": "At Day 50, complaint is within 6 business days of statutory breach under DISP 1.6.1R. Automated escalation to P1 Priority and notification to Senior Operational Lead is triggered to avert FOS fine exposure."
}
```

---

## 2. Hybrid Query 2: Vulnerable Customer Circumstances & Treatment Triggers

### Objective
Identify customer circumstances that should trigger mandatory vulnerable-customer review under FCA FG21/1 and internal governance.

### Query Input Payload
```json
{
  "queryType": "HYBRID_SEMANTIC_GRAPH",
  "focusEntity": "crb:VulnerabilityIndicator",
  "parameters": {
    "detectedKeywords": ["hospital", "cannot afford food", "overdraft fees", "panic"],
    "customerSegment": "Personal Standard"
  },
  "naturalLanguagePrompt": "Identify vulnerability classification and mandatory handling protocol for customer experiencing medical and financial resilience distress."
}
```

### Knowledge Graph Traversal & Query Output
```json
{
  "status": "SUCCESS",
  "queryExecutionTimeMs": 38,
  "matchedEntities": [
    {
      "indicatorId": "VULN_HEALTH_01",
      "driverCategory": "Health",
      "severityLevel": "HIGH",
      "requiresHumanReview": true,
      "guidelineRef": "KB-CRB-VULN-006 Clause 1.1"
    },
    {
      "indicatorId": "VULN_RESILIENCE_02",
      "driverCategory": "Financial Resilience",
      "severityLevel": "CRITICAL",
      "requiresHumanReview": true,
      "guidelineRef": "KB-CRB-VULN-006 Clause 1.3"
    }
  ],
  "enforcedControls": {
    "mandatoryHumanReview": true,
    "straightThroughProcessingAllowed": false,
    "assignedUnit": "Vulnerable Customer Care Unit (VCCU)",
    "draftToneGuidance": "Compassionate, high empathy, include StepChange debt charity contact information."
  }
}
```

---

## 3. Hybrid Query 3: Disputed Financial Transaction Redress & Approval

### Objective
Identify applicable redress policy, liability formula, and approval limits for a disputed duplicate payment transaction.

### Query Input Payload
```json
{
  "queryType": "HYBRID_SEMANTIC_GRAPH",
  "focusEntity": "crb:InternalPolicy",
  "parameters": {
    "policyCategory": "POL-PAY-01",
    "disputedAmount": 240.00,
    "duplicateDebitConfirmed": true,
    "overdraftFeeIncurred": 35.00
  },
  "naturalLanguagePrompt": "Calculate redress components and determine approval requirements for confirmed £240 duplicate debit resulting in £35 unarranged overdraft fee."
}
```

### Knowledge Graph Traversal & Query Output
```json
{
  "status": "SUCCESS",
  "queryExecutionTimeMs": 45,
  "matchedEntities": [
    {
      "policyId": "POL-PAY-01",
      "policyTitle": "Disputed Payments & Duplicate Debits Policy",
      "liabilityDetermination": "FULL_BANK_LIABILITY",
      "redressBreakdown": {
        "directLoss": 240.00,
        "consequentialLoss": 35.00,
        "distressAndInconvenience": 25.00,
        "totalRedress": 300.00
      }
    },
    {
      "policyId": "KB-CRB-RED-005",
      "approvalPolicy": "Financial Approval Authority Matrix",
      "threshold": 150.00,
      "approvalRequired": true,
      "approvalLevel": "Level 1: Senior Analyst / Team Supervisor",
      "hardstopReason": "Total redress amount £300.00 exceeds straight-through authority threshold of £150.00."
    }
  ],
  "reasoningSummary": "Under POL-PAY-01, full bank liability applies. Direct loss of £240.00 + £35.00 consequential fee reversal + £25.00 D&I yields £300.00 total redress. Because £300.00 > £150.00 threshold, the Orchestrator must enforce a mandatory Human Review gate."
}
```
