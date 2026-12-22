# Agentic Complaints Management – Clearview Retail Bank plc
## Phase 1: Requirements Analysis, Architecture & Project Baseline

**Document Version:** 1.0.0  
**Date:** 2026-12-09  
**Status:** Baseline Draft for Stakeholder Approval  
**Author:** Enterprise Solution Architect & Agentic AI Specialist  

---

## 1. Executive Summary & Business Context

**Clearview Retail Bank plc** is a prominent UK-regulated retail banking institution with £38 billion in Assets Under Management (AUM), serving 3.2 million retail and SME customers across a 420-branch network, digital channels (mobile app, online banking), telephone contact centres, email, and social media.

### 1.1 Current Operational Pain Points (AS-IS)
* **High Volume:** Over 50,000 complaints logged monthly across multiple disconnected intake channels.
* **First-Level Misrouting:** ~40% of incoming complaints are misclassified or routed to incorrect operational departments, adding 48–72 hours of triage friction.
* **Extended Resolution Cycles:** Average resolution time stands at 7–10 business days, leading to FCA DISP regulatory breach risks.
* **Manual Evidence Collection:** Analysts spend >60% of their handling time navigating core banking, card dispute portals, CRM records, and communication archives.
* **High Operational Cost:** Average processing cost per complaint is £48.
* **Vulnerable Customer Risk:** ~14% of complainants present vulnerability indicators (health, life events, resilience, capability) that require mandatory specialized handling under FCA Consumer Duty (FG21/1).
* **Regulatory Fine Exposure:** Cumulative non-compliance exposure is estimated at £12 million under FCA DISP dispute resolution rules.

### 1.2 Target Business Objectives (TO-BE)
* **Intelligent Triage:** Automate complaint categorization, sentiment extraction, urgency/priority assignment (P1/P2/P3), and vulnerability detection with confidence scoring.
* **Automated Evidence Gathering:** Integrate with core account systems, transaction ledgers, card dispute platforms, and CRM history via Model Context Protocol (MCP) tools.
* **Policy-Grounded Assessment:** Ground liability, redress, and regulatory timelines in verified internal policies and FCA DISP / Consumer Duty rules using Context Studio.
* **Controlled Resolution Drafting:** Produce customer-centric Summary Resolution Communications (SRC) and Final Response Letters (FRL) with full explainability.
* **Deterministic Guardrails & Human-in-the-Loop (HITL):** Enforce mandatory human review for vulnerable customers, redress > £150, legal escalation threats, and low-confidence agent assessments (<90%).
* **Immutable Auditability:** Generate end-to-end cryptographic and structured audit events for every tool execution, policy retrieval, agent reasoning step, and supervisor override.

---

## 2. Requirements Traceability Matrix (RTM)

| Requirement ID | Business & Regulatory Driver | Agent / Subsystem | Functional Scope | Verification Method |
| :--- | :--- | :--- | :--- | :--- |
| **RTM-01** | Multi-channel complaint intake | Ingestion Engine & Triage Agent | Capture complaints from Mobile, Branch, Call Centre, Email, Web with unique reference generation (`CRB-YYYY-XXXXX`). | Integration Test / End-to-End Test |
| **RTM-02** | Misrouting reduction & categorization | Triage Agent | Classify complaint category (Payments, Card Services, Accounts, Loans/Mortgages, Digital Services) with confidence score. | 300-Case Evaluation Matrix |
| **RTM-03** | Priority & SLA assignment | Triage Agent & Orchestrator | Assign P1 (4h), P2 (24h), P3 (72h) SLAs based on severity, regulatory timing (3-day SRC, 8-week statutory FRL). | Unit / Automated Test |
| **RTM-04** | Vulnerability detection (Consumer Duty) | Triage Agent & Guardrail Layer | Identify health, life event, financial resilience, and capability vulnerability indicators; trigger mandatory HITL review. | Evaluation Test (Case 3) |
| **RTM-05** | Core banking evidence retrieval | Evidence Agent & MCP Broker | Retrieve accounts, transactions, card disputes, and CRM communication logs via `secure-query-executor`. | MCP Contract Test (Cases 1, 2) |
| **RTM-06** | Evidence gap identification | Evidence Agent | Flag missing documentation or incomplete transaction trails for investigator follow-up. | Unit Test |
| **RTM-07** | Regulatory & internal policy reasoning | Policy Agent & Context Studio | Match complaint facts to FCA DISP 1.6 rules, Consumer Duty principles, and CRB internal redress guidelines. | Context Hybrid Query Validation |
| **RTM-08** | Redress recommendation & cap control | Policy Agent & Guardrail Layer | Calculate financial/goodwill redress; enforce hard approval gate if redress > £150. | Evaluation Test (Case 4) |
| **RTM-09** | Legal threat & regulatory risk escalation | Policy & Triage Agents | Detect litigation, ombudsman (FOS), or regulator threats; trigger immediate P1 escalation to Legal/Compliance. | Evaluation Test (Case 5) |
| **RTM-10** | Explainable draft generation | Draft Agent | Synthesize investigation findings, policy justification, and redress into clear, compassionate customer letters. | Draft Quality Scoring |
| **RTM-11** | Human-in-the-Loop approval workflow | Supervisor Portal & Backend Engine | Enforce role-based approve, reject, modify redress, request evidence, or escalate decisions before dispatch. | UI & API Test |
| **RTM-12** | Immutable audit trail & compliance reporting | Audit Service & MCP Logger | Persist chronological execution events, agent inputs/outputs, model parameters, and timestamps. | Database & Schema Validation |

---

## 3. Functional Requirements Specification

### FR-01: Omnichannel Intake & Registration
* The system shall generate a globally unique, tamper-proof Complaint Reference Number (format: `CRB-YYYY-XXXXX`).
* The system shall validate and sanitize raw complaint payload across text, metadata, channel origin, customer identifiers, and submission timestamp.

### FR-02: Agentic Triage & Sentiment/Vulnerability Analysis
* **Triage Agent** shall analyze customer narrative to extract:
  * Primary Complaint Category & Subcategory.
  * Affected Banking Product(s).
  * Customer Sentiment (Frustrated, Distressed, Neutral, Angry).
  * Vulnerability Indicators (Health condition, Bereavement, Job loss, Low literacy, Financial difficulty).
  * Priority Level: **P1 (Urgent/Distressed/Legal - 4h SLA)**, **P2 (Standard Financial - 24h SLA)**, **P3 (Informational/Service - 72h SLA)**.
  * Recommended specialist handling unit.

### FR-03: Evidence Harvesting via Secure MCP Tools
* **Evidence Agent** shall invoke mock banking core adapters via MCP:
  * Customer master record (demographics, segment, tenure, risk flags).
  * Transaction history (timestamps, MCC codes, balances, counterparty details).
  * Card dispute lifecycle data (chargebacks, ATM logs, authorization traces).
  * CRM interactions and omnichannel contact history.
* The agent shall generate an Evidence Summary Report with exact source citations and timestamped logs.

### FR-04: Grounded Policy & Regulatory Liability Assessment
* **Policy Agent** shall query the Context Studio ontology to match facts against:
  * FCA DISP (Dispute Resolution: Complaints) rules (DISP 1.4, 1.6, 1.7).
  * FCA Consumer Duty (PRIN 2A).
  * Clearview Retail Bank Internal Policies (Disputed Transaction Policy, ATM Failure Compensation, Vulnerable Customer Support Charter, Goodwill & Distress Framework).
* The Policy Agent shall compute bank liability (Full, Partial, Zero), assign rationale, and recommend a specific redress figure (£).

### FR-05: Customer Resolution Drafting & Package Assembly
* **Draft Agent** shall compile:
  * Formal Customer Letter (plain English, empathetic tone, transparent explanation of findings).
  * Detailed internal Audit Package for supervisors and compliance teams.
  * Clear next-step guidance including Financial Ombudsman Service (FOS) referral rights.

### FR-06: Deterministic Guardrails & State Machine Orchestration
* The Orchestration Engine shall enforce hardstops in backend code:
  * `IF vulnerable_customer == true THEN require_human_approval(reason='Vulnerable Customer Protocol')`
  * `IF recommended_redress > 150.00 THEN require_human_approval(reason='High Redress Threshold Exceeded')`
  * `IF legal_threat == true OR fca_breach_risk == true THEN escalate_to_specialist(team='Legal & Regulatory Compliance')`
  * `IF confidence_score < 0.90 THEN route_to_supervisor(reason='Low Confidence Machine Decision')`

### FR-07: Interactive Supervisor & Analyst Dashboard
* Single-pane-of-glass dashboard built on IBM Carbon Design System featuring:
  * Real-time KPI summary tiles (Active, P1, Breaches, Pending HITL, Vulnerable).
  * Searchable and filterable Complaint Registry with SLA timers.
  * Real-time Agent Execution Monitor displaying streaming steps, prompts, tool payloads, and reasoning graphs.
  * Human Review & Decision Panel for overrides, approvals, and evidence re-solicitation.
  * Full chronological Audit Timeline view.

---

## 4. Non-Functional Requirements Specification

* **NFR-01: Performance & Latency:** Automated multi-agent processing pipeline shall complete in < 8.0 seconds for standard synthetic complaint evaluation.
* **NFR-02: Deterministic Rule Execution:** Guardrail enforcement and approval requirements must be computed in deterministic backend business logic, not solely by non-deterministic LLM prompting.
* **NFR-03: Security & Access Control:** Role-Based Access Control (RBAC) supporting `Analyst`, `Supervisor`, `Compliance Officer`, and `System Admin`. Sensitive customer data (PII/account numbers) masked where appropriate.
* **NFR-04: Availability & Reliability:** Resilient orchestration handling graceful degradation, tool retry with exponential backoff, and state preservation.
* **NFR-05: Explainability & Source Grounding:** 100% of policy decisions and redress recommendations must reference specific clause IDs from Context Studio.
* **NFR-06: Modularity & Protocol Compliance:** Integration with external tools via Model Context Protocol (MCP) JSON-RPC standards.
* **NFR-07: Design System Compliance:** UI must strictly adhere to IBM Carbon Design System v11 tokens, typography, data visualization, and accessibility standards (WCAG 2.1 AA).

---

## 5. System Architecture & Multi-Agent Design

```
+----------------------------------------------------------------------------------------------------+
|                                      FRONTEND PRESENTATION LAYER                                    |
|                     Next.js 14 / TypeScript / IBM Carbon Design System v11                          |
|  +--------------------+  +---------------------+  +---------------------+  +--------------------+   |
|  | Supervisor Portal  |  | Complaint Registry  |  | Agent Monitor (Live)|  | Human Review Panel |   |
|  +--------------------+  +---------------------+  +---------------------+  +--------------------+   |
+--------------------------------------------------+-------------------------------------------------+
                                                   | REST / JSON-RPC / WebSocket
+--------------------------------------------------v-------------------------------------------------+
|                                    BACKEND API & ORCHESTRATION                                      |
|                                     FastAPI (Python 3.11)                                          |
|  +-----------------------------------------------------------------------------------------------+ |
|  |                                  COMPLAINT STATE ORCHESTRATOR                                 | |
|  |   - Finite State Machine       - Guardrail Interceptors      - Human Approval Gatekeeper      | |
|  |   - Execution Timing & SLAs    - Session Context Storage     - Event Audit Dispatcher         | |
|  +-----------------+-------------------+-------------------+-------------------+-----------------+ |
|                    |                   |                   |                   |                   |
|                    v                   v                   v                   v                   |
|           +-----------------+ +-----------------+ +-----------------+ +-----------------+          |
|           |  TRIAGE AGENT   | | EVIDENCE AGENT  | |  POLICY AGENT   | |   DRAFT AGENT   |          |
|           | (Categorization,| |  (Core Data &   | | (DISP, Redress, | | (Customer Comms |          |
|           |  SLA, Sentiment,| | Transaction Log | | Liability Rules,| | & Audit Package |          |
|           |  Vulnerability) | |   Harvesting)   | | Context Studio) | |   Generation)   |          |
|           +--------+--------+ +--------+--------+ +--------+--------+ +--------+--------+          |
+--------------------|-------------------|-------------------|-------------------|-------------------+
                     |                   |                   |                   |
+--------------------v-------------------v-------------------v-------------------v-------------------+
|                                      MODEL CONTEXT PROTOCOL (MCP)                                   |
|  +---------------------------+ +----------------------------+ +----------------------------------+  |
|  |   secure-query-executor   | | context-broker-hybrid-query| |      audit-logger-service        |  |
|  |  (Core Banking & Dispute) | | (Context Studio Ontology)  | |   (Immutable Compliance Audit)   |  |
|  +---------------------------+ +----------------------------+ +----------------------------------+  |
+--------------------------------------------------+-------------------------------------------------+
                                                   |
+--------------------------------------------------v-------------------------------------------------+
|                                        DATA & KNOWLEDGE LAYER                                       |
|  +---------------------------+ +----------------------------+ +----------------------------------+  |
|  | PostgreSQL / SQLite DB    | | Context Studio Knowledge   | | Mock Core Banking Adapters       |  |
|  | (Complaints, Audit, State)| | (JSON-LD Ontology & Rules) | | (Accounts, Ledger, CRM, Cards)   |  |
|  +---------------------------+ +----------------------------+ +----------------------------------+  |
+----------------------------------------------------------------------------------------------------+
```

---

## 6. Technology Stack Decision & Justification

| Layer | Selected Technology | Version | Justification |
| :--- | :--- | :--- | :--- |
| **Frontend Framework** | **Next.js / React** | 14.x | Enterprise React framework supporting server/client hybrid rendering, fast routing, and production build optimization. |
| **UI Component Library** | **IBM Carbon Design System** | `@carbon/react` v1.x / Carbon v11 | Required enterprise design standard for IBM-aligned banking solutions; enterprise-grade accessibility, tables, modals, and telemetry tiles. |
| **Backend API** | **FastAPI (Python)** | 0.110+ (Python 3.11) | High-performance asynchronous REST framework with native Pydantic schema validation, automatic OpenAPI docs, and rich AI/MCP ecosystem compatibility. |
| **Agent Core & Reasoning** | **Specification-Driven Agent Engine** | Python 3.11 / Pydantic v2 | Deterministic prompt contracts, strict JSON Schema parsing, guardrail interceptors, and fallback handling. |
| **Tool Protocol** | **Model Context Protocol (MCP)** | v1.0 Spec compliant | Standardized JSON-RPC 2.0 tool interface decoupling agents from underlying banking databases and policy knowledge graphs. |
| **Database** | **PostgreSQL / SQLite (SQLAlchemy 2.0)** | 2.0+ | Relational schema with transactional consistency, JSONB support for agent payloads, and automated migration capability. |
| **Testing Suite** | **pytest / jest** | Latest | Comprehensive unit, integration, and 300-case evaluation matrix automated runner. |

---

## 7. Project Folder Structure

```
agentic-complaints-management/
├── backend/                        # FastAPI Application & API Endpoints
│   ├── app/
│   │   ├── api/                    # REST routes (complaints, supervisor, agents, audit)
│   │   ├── core/                   # Config, security, database sessions
│   │   ├── models/                 # SQLAlchemy ORM models
│   │   ├── schemas/                # Pydantic request/response schemas
│   │   ├── services/               # Complaint service, audit service, SLA calculator
│   │   └── main.py                 # FastAPI application entrypoint
│   └── tests/                      # Backend automated test suite
├── agents/                         # The 4 Specialist Agents + Prompt Contracts
│   ├── triage/                     # Triage Agent logic, prompt, and parser
│   ├── evidence/                   # Evidence Agent logic, prompt, and tool orchestrator
│   ├── policy/                     # Policy Agent logic, prompt, and rule engine
│   ├── draft/                      # Draft Agent logic, prompt, and response builder
│   └── base_agent.py               # Abstract base agent interface
├── orchestration/                  # Master Orchestrator & State Machine
│   ├── state_machine.py            # Finite state transitions & validation
│   ├── guardrails.py               # Deterministic business rules (Vulnerability, £150 cap, Legal)
│   ├── coordinator.py              # Sequential agent pipeline runner
│   └── audit_dispatcher.py         # Structured event publisher
├── mcp/                            # Model Context Protocol Tools
│   ├── secure_query_executor.py    # Banking mock database MCP tool
│   ├── context_broker.py           # Context Studio hybrid query MCP tool
│   ├── notification_service.py     # Channel notification MCP tool
│   ├── audit_logger.py             # Compliance audit persistence MCP tool
│   └── mcp_server.py               # MCP server host
├── context-studio/                 # Context Studio Knowledge & Ontology
│   ├── complaints-ontology.jsonld  # 20-entity JSON-LD ontology
│   ├── bank-profile.md             # Clearview Retail Bank profile
│   ├── complaint-taxonomy.md       # Multi-level taxonomy & routing
│   ├── regulatory-context.md       # FCA DISP & Consumer Duty rules
│   ├── internal-policies.md        # Bank operational policies
│   ├── redress-policy.md           # Redress calculation & limits
│   ├── vulnerability-guidelines.md # Vulnerability identification matrices
│   └── context-query-examples.md   # Hybrid queries & validation outputs
├── process-studio/                 # Process Studio Blueprints & App Kit
│   ├── as-is-process.md            # AS-IS process analysis & bottlenecks
│   ├── to-be-process.md            # TO-BE agentic workflow definition
│   ├── outcome-blueprint/          # Process outcomes & SLA matrices
│   ├── enterprise-app-kit/         # UI layout & integration mappings
│   ├── integration-specifications/ # API & MCP integration specs
│   └── agent-contracts/            # Agent hand-off specifications
├── specs/                          # Specification-Driven Development (SDD)
│   ├── constitution.md             # Core solution principles & invariant constraints
│   ├── AGENTS.md                   # Agent definitions, boundaries & schemas
│   ├── spec.md                     # Comprehensive technical specification
│   ├── plan.md                     # Implementation plan
│   ├── tasks.md                    # Detailed task breakdown & checklist
│   └── evaluation-matrix.md        # 300-case synthetic evaluation matrix & ground truth
├── frontend/                       # Next.js + IBM Carbon Design System Application
│   ├── src/
│   │   ├── app/                    # Next.js App Router pages (Dashboard, Complaints, Monitor, Review)
│   │   ├── components/             # Carbon Design System UI components
│   │   ├── hooks/                  # Data fetching and live polling hooks
│   │   ├── services/               # API client services
│   │   └── types/                  # TypeScript interface definitions
│   ├── package.json
│   └── tsconfig.json
├── db/                             # Synthetic Banking Data & Database Seeders
│   ├── seed_data.py                # 300 synthetic complaint generator & 5 demo cases
│   ├── schema.sql                  # Relational schema definition
│   └── mock_core_banking.json      # Mock customer, account, and transaction store
├── presentation/                   # PowerPoint Deck & Assets
│   ├── Agentic_Complaints_Management_Demo.pptx # 15-Slide Executive & Technical Deck
│   └── generate_deck.py            # Automated OpenXML presentation builder
├── demo/                           # Video Presenter Script & Walkthrough Guide
│   ├── presenter_script_13min.md   # 13-minute exact video demonstration script
│   └── scenario_walkthroughs.md    # 5 demo scenario step-by-step guides
├── README.md                       # Project Overview & Setup Instructions
└── AGENTS.md                       # Workspace root agent documentation
```

---

## 8. Implementation Roadmap (Phases 1 to 10)

```mermaid
gantt
    title Clearview Retail Bank - Agentic Complaints Management Implementation Roadmap
    dateFormat  YYYY-MM-DD
    section Phase 1-3
    Phase 1: Requirements & Architecture Baseline  :done, p1, 2026-12-09, 1d
    Phase 2: Context Studio Knowledge & Ontology   :active, p2, 2026-12-10, 1d
    Phase 3: Process Studio AS-IS/TO-BE Design     :p3, 2026-12-11, 1d
    section Phase 4-5
    Phase 4: SDD Specs, Prompts & 300-Case Matrix  :p4, 2026-12-12, 1d
    Phase 5: Stakeholder Approval Gate             :p5, 2026-12-13, 1d
    section Phase 6-8
    Phase 6: Full-Stack App & MCP Development      :p6, 2026-12-14, 2d
    Phase 7: 4 Agents & Orchestrator Validation    :p7, 2026-12-16, 1d
    Phase 8: 5 Demo Scenarios & 300-Case Evaluation:p8, 2026-12-17, 1d
    section Phase 9-10
    Phase 9: PowerPoint (15 Slides) & 13-min Script:p9, 2026-12-18, 1d
    Phase 10: Final Validation, Audit & Delivery   :p10, 2026-12-19, 1d
```

---

## 9. Next Step & Stakeholder Review Gate

Phase 1 requirements analysis, RTM, functional/non-functional specifications, enterprise architecture, technology stack, folder structure, and roadmap are established.
Awaiting stakeholder confirmation to proceed to **Phase 2: Context Studio Implementation & Knowledge Configuration**.
