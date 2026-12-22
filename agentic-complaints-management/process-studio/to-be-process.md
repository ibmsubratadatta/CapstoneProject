# Process Studio: TO-BE Agentic Complaints Management Process

**Process Reference:** `PRC-CRB-TOBE-02`  
**Architecture:** 4 Specialist Agents + Central Orchestrator + MCP Layer + HITL  
**Status:** Target Enterprise Specification  
**Last Updated:** 2026-12-09  

---

## 1. TO-BE Agentic Workflow Diagram

```mermaid
flowchart TD
    Start([Complaint Ingestion\nOmnichannel Intake]) --> IntakeValidation[Format Validation & Ref Generation\nCRB-YYYY-XXXXX]
    IntakeValidation --> Orchestrator[Orchestration Engine\nState Machine Initialized]
    
    subgraph AgentPipeline ["Multi-Agent Execution Pipeline (Sequential & Guarded)"]
        Orchestrator --> Triage[1. TRIAGE AGENT\n- Categorization & Sentiment\n- Vulnerability Extraction\n- Priority P1/P2/P3 & SLA Target]
        
        Triage --> Evidence[2. EVIDENCE AGENT\n- Harvest Core Accounts & Ledger\n- ATM & Card Dispute Trace\n- CRM Interaction Log\n- Gap Analysis via MCP]
        
        Evidence --> Policy[3. POLICY AGENT\n- Context Studio Hybrid Query\n- FCA DISP & Consumer Duty\n- Liability & Redress Formula\n- Approval Requirement Logic]
        
        Policy --> Draft[4. DRAFT AGENT\n- Customer Letter Generation\n- Plain English & Empathetic Tone\n- Summary Resolution (SRC) / FRL\n- Complete Audit Package]
    end
    
    Draft --> GuardrailEvaluation{Guardrail Triggered?\n- Vulnerable Customer == true\n- Redress > £150.00\n- Legal / FOS Threat == true\n- Confidence < 90%}
    
    GuardrailEvaluation -->|Yes: Mandatory Trigger| HITLQueue[Human Review Panel (HITL)\nSupervisor / VCCU Queue]
    GuardrailEvaluation -->|No: Straight-Through Safe| AutoApprove[Straight-Through Auto-Approve]
    
    HITLQueue --> HumanDecision{Supervisor Decision}
    HumanDecision -->|Approve / Override| Dispatch[Notification Service (MCP)\nDispatched to Customer]
    HumanDecision -->|Reject / Request Re-Investigation| ReInvestigate[Route back to Evidence/Policy]
    ReInvestigate --> Evidence
    
    AutoApprove --> Dispatch
    Dispatch --> AuditLog[Audit Logger (MCP)\nImmutable Compliance Ledger]
    AuditLog --> Closed([Complaint Resolved & Closed])
```

---

## 2. Agent Responsibilities & Pipeline Contracts

### Step 1: Ingestion & Reference Allocation
* **Trigger:** Customer submits complaint via Mobile App, Web, Branch, Phone, or Email.
* **Orchestrator Action:** Validates schema, generates unique reference `CRB-YYYY-XXXXX`, logs `INTAKE_RECORDED` audit event.

### Step 2: Triage Agent Execution
* **Input:** Raw complaint text, customer identifier, channel, submission timestamp.
* **Responsibilities:**
  * Categorize into Level 1/2 taxonomy (`CAT-PAY`, `CAT-CARD`, `CAT-ACC`, `CAT-MORT`, `CAT-DIG`, `CAT-SVC`).
  * Extract sentiment, urgency, and vulnerability indicators (`VULN_HEALTH`, `VULN_RESILIENCE`, `VULN_LIFE_EVENT`, `VULN_CAPABILITY`).
  * Compute priority (`P1` - 4h, `P2` - 24h, `P3` - 72h) and target resolution date.
* **Output:** Structured Triage Contract JSON.

### Step 3: Evidence Agent Execution
* **Input:** Customer ID, account number, transaction references, complaint timeframe.
* **Responsibilities:**
  * Execute `secure-query-executor` MCP tool against core account balances, transaction ledgers, ATM electronic journals, card dispute logs, and CRM communications.
  * Identify missing evidentiary elements.
* **Output:** Structured Evidence Dossier JSON with cryptographic hashes and timestamps.

### Step 4: Policy Agent Execution
* **Input:** Triage contract, Evidence dossier, complaint category.
* **Responsibilities:**
  * Execute `context-broker-hybrid-query` MCP tool to retrieve applicable FCA DISP clauses and Clearview internal policies (`POL-PAY-01`, `POL-ATM-02`, `KB-CRB-RED-005`).
  * Determine bank liability (Full, Partial, Zero) and calculate breakdown of redress (£ direct loss, £ consequential loss, £ distress/inconvenience).
  * Evaluate hardstop conditions (vulnerability, £150 cap, legal threats).
* **Output:** Structured Policy Assessment Contract JSON.

### Step 5: Draft Agent Execution
* **Input:** Full context from Triage, Evidence, and Policy agents.
* **Responsibilities:**
  * Generate customer-friendly resolution letter (Summary Resolution Communication or Final Response Letter) adhering to plain English and FCA DISP transparency rules.
  * Compile comprehensive Internal Audit & Case Package for supervisors.
* **Output:** Structured Draft Package JSON.

### Step 6: Guardrail Evaluation & Human-in-the-Loop (HITL) Gate
* **Backend Enforced Deterministic Rules:**
  1. `IF is_vulnerable == true -> MANDATORY_SUPERVISOR_APPROVAL`
  2. `IF total_redress > 150.00 -> MANDATORY_SUPERVISOR_APPROVAL`
  3. `IF legal_threat == true -> ESCALATE_TO_LEGAL_COMPLIANCE`
  4. `IF confidence_score < 0.90 -> ROUTE_TO_SENIOR_ANALYST`
* **Supervisor Actions:** Approve, Reject, Override Redress (with mandatory justification), or Request Additional Evidence.

### Step 7: Dispatch & Immutable Compliance Audit
* **Action:** `notification-service` dispatches letter via customer preferred channel.
* **Audit:** `audit-logger` records complete snapshot to compliance database.
