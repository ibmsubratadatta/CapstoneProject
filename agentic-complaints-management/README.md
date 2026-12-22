# Agentic Complaints Management – Clearview Retail Bank plc

Enterprise-grade Agentic Complaints Management solution purpose-built for **Clearview Retail Bank plc**, designed under UK Financial Conduct Authority (FCA DISP) and Consumer Duty regulatory standards.

---

## 1. Project Overview

* **Organisation:** Clearview Retail Bank plc (UK Retail & SME Bank, £38B AUM, 3.2M Customers)
* **Core Architecture:** Multi-Agent Orchestration with 4 Specialist Agents (`Triage`, `Evidence`, `Policy`, `Draft`) + Central Orchestration Layer
* **Tool Standard:** Model Context Protocol (MCP) JSON-RPC 2.0 Integration
* **User Interface:** Next.js 14 / TypeScript with IBM Carbon Design System v11
* **Backend:** FastAPI (Python 3.11) with SQLAlchemy ORM and PostgreSQL / SQLite
* **Knowledge Grounding:** Context Studio JSON-LD Ontology & FCA DISP Rule Graph
* **Process Blueprint:** Process Studio AS-IS & TO-BE Agentic Workflow Specification

---

## 2. Directory Structure

```
agentic-complaints-management/
├── backend/            # FastAPI REST API & Orchestration Server
├── agents/             # 4 Specialist Agents (Triage, Evidence, Policy, Draft)
├── orchestration/      # State Machine, Guardrails, Human-in-the-Loop Gatekeeper
├── mcp/                # Model Context Protocol Tools (Banking Core, Context, Audit)
├── context-studio/     # JSON-LD Ontology, Taxonomy, FCA DISP & Bank Policies
├── process-studio/     # AS-IS & TO-BE Blueprints, Integration Specs, App Kit
├── specs/              # SDD Specifications, Constitution, Prompts & Evaluation Matrix
├── frontend/           # Next.js + IBM Carbon Design System Application
├── db/                 # 300 Synthetic Complaint Data & Mock Core Banking
├── presentation/       # 15-Slide Executive & Technical PowerPoint Deck
├── demo/               # 13-Minute Video Presenter Script & Scenario Walkthroughs
└── docs/               # Requirements, Architecture, and Phase Deliverables
```

---

## 3. Key Demonstration Scenarios

1. **Case 1: Duplicate Charges** – Straight-through transaction evidence harvesting, policy liability confirmation, and resolution drafting.
2. **Case 2: ATM Transaction Failure** – Real-time switch & ledger reconciliation and goodwill credit calculation.
3. **Case 3: Vulnerable Customer** – Proactive vulnerability detection and mandatory Human-in-the-Loop review.
4. **Case 4: High Redress (>£150)** – Redress calculation exceeding £150 triggering a hard supervisor approval gate.
5. **Case 5: Legal Threat & Regulatory SLA Risk** – Fast-track P1 escalation and specialist routing for litigation/ombudsman risks.

---

## 4. Phase 1 Deliverables Summary

Detailed documentation is available in [`docs/phase1-requirements-architecture.md`](docs/phase1-requirements-architecture.md).
