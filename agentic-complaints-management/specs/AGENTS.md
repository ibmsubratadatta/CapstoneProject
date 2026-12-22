# Specification-Driven Development: Agent Architecture & Contracts (AGENTS.md)

**Document ID:** `SDD-AGENTS-002`  
**System:** Clearview Retail Bank Agentic Complaints Management  
**Architecture:** 4 Specialist Agents + Central Master Orchestrator  
**Protocol:** Model Context Protocol (MCP) JSON-RPC 2.0  
**Last Updated:** 2026-12-09  

---

## 1. Specialist Agent Directory

```
+----------------------------------------------------------------------------------------------------+
|                                    CLEARVIEW AGENT DIRECTORY                                       |
+-------------------+-------------------+-------------------+-------------------+--------------------+
| 1. TRIAGE AGENT   | 2. EVIDENCE AGENT | 3. POLICY AGENT   | 4. DRAFT AGENT    | ORCHESTRATOR       |
| - Classification  | - Mock Core Data  | - Context Studio  | - Plain English   | - State Machine    |
| - Sentiment Score | - Ledger & ATM    | - FCA DISP Rules  | - SRC & FRL Draft | - Guardrails Inter |
| - Vulnerability   | - Dispute Record  | - Liability Calc  | - Audit Package   | - HITL Gatekeeper  |
| - Priority (P1-3) | - Evidence Gap    | - Redress Matrix  | - Authorize Flag  | - Event Dispatcher |
+-------------------+-------------------+-------------------+-------------------+--------------------+
```

---

## 2. Agent 1: Triage Agent Contract

* **ID:** `CRB-AGENT-TRIAGE`
* **Role:** Intake, Classification, Sentiment, and Vulnerability Triage Specialist.
* **Boundary:** Processes raw customer narrative and metadata; produces structured classification without deciding liability or contacting core transaction databases.
* **Task:**
  1. Extract customer name, product family, and intake channel.
  2. Categorize complaint into Level 1/2 taxonomy (`CAT-PAY`, `CAT-CARD`, `CAT-ACC`, `CAT-MORT`, `CAT-DIG`, `CAT-SVC`).
  3. Analyze customer sentiment (`POSITIVE`, `NEUTRAL`, `FRUSTRATED`, `ANGRY`, `DISTRESSED`).
  4. Detect vulnerability indicators under FCA FG21/1 drivers (Health, Life Events, Resilience, Capability).
  5. Assign Priority Level (`P1` - 4h, `P2` - 24h, `P3` - 72h) and target resolution date.
  6. Recommend specialist handling unit.

---

## 3. Agent 2: Evidence Agent Contract

* **ID:** `CRB-AGENT-EVIDENCE`
* **Role:** Automated Evidence Harvester & Forensic Ledger Specialist.
* **Boundary:** Retrieves data via `secure-query-executor` MCP tool; does not interpret policy or determine compensation amounts.
* **Task:**
  1. Retrieve customer master profile and account relationship records.
  2. Query transaction ledger for disputed timestamps, amounts, and merchant data.
  3. Inspect ATM switch logs, cassette reconciliation balances, and terminal sensor alarms.
  4. Retrieve card dispute records, chargeback status, and provisional credits.
  5. Extract recent CRM interactions and telephone contact notes.
  6. Perform gap analysis to flag missing customer receipts or ledger entries.

---

## 4. Agent 3: Policy Agent Contract

* **ID:** `CRB-AGENT-POLICY`
* **Role:** Regulatory Reasoning, Liability Assessment, and Redress Specialist.
* **Boundary:** Queries Context Studio ontology via `context-broker-hybrid-query` MCP tool; calculates liability and redress mathematically; enforces governance limits.
* **Task:**
  1. Ground complaint facts in FCA DISP rules (DISP 1.4, 1.5, 1.6) and Consumer Duty principles.
  2. Retrieve Clearview internal policies (`POL-PAY-01`, `POL-ATM-02`, `POL-DIG-03`, `POL-ACC-04`, `KB-CRB-RED-005`).
  3. Determine bank liability: `FULL_BANK_LIABILITY`, `PARTIAL_LIABILITY`, `ZERO_LIABILITY`, or `UNRESOLVED_DISPUTE`.
  4. Compute redress breakdown (Direct Financial Loss + Consequential Loss + Distress & Inconvenience).
  5. Flag approval requirements (Vulnerability, Redress > £150.00, Legal threats, Confidence < 90%).

---

## 5. Agent 4: Draft Agent Contract

* **ID:** `CRB-AGENT-DRAFT`
* **Role:** Customer Communications, Resolution Drafting, and Case Assembly Specialist.
* **Boundary:** Assembles customer-ready communication and internal audit packages; strictly prevented from auto-dispatching when approvals are pending.
* **Task:**
  1. Generate plain English, empathetic customer resolution letter.
  2. Structure letter as Summary Resolution Communication (SRC) or Final Response Letter (FRL).
  3. Include mandatory statutory FOS 6-month referral rights.
  4. Assemble comprehensive Internal Audit Package summarizing evidence citations and policy justifications.
  5. Set `requiresSupervisorSignoff` flag.

---

## 6. Orchestration Agent / Coordinator Contract

* **ID:** `CRB-AGENT-ORCHESTRATOR`
* **Role:** Master Pipeline Coordinator, State Machine Enforcer, and Guardrail Gatekeeper.
* **Boundary:** Coordinates execution of all specialist agents, manages state persistence, executes deterministic guardrails, and records audit trails.
* **State Transitions:**
  `INTAKE` -> `TRIAGED` -> `EVIDENCE_GATHERED` -> `POLICY_EVALUATED` -> `DRAFTED` -> `PENDING_APPROVAL` / `RESOLVED` -> `CLOSED`.
