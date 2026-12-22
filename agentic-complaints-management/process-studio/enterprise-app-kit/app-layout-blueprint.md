# Process Studio: Enterprise App Kit Layout Blueprint

**Document Reference:** `EAK-CRB-001`  
**Design System:** IBM Carbon Design System v11 (`@carbon/react`)  
**Theme:** Carbon White / G10 Enterprise Banking  
**Last Updated:** 2026-12-09  

---

## 1. Application Layout Shell

```
+----------------------------------------------------------------------------------------------------+
|  IBM Carbon Header: [Clearview Retail Bank] | Complaints Management Platform | [Search] [User: Sup] |
+----------------------------------------------------------------------------------------------------+
| Carbon SideNav     | Main Content Region (Fluid Grid 16 Columns)                                   |
| - 📊 Dashboard     |                                                                               |
| - 📁 Complaints    | [Screen Specific Header & Action Bar]                                         |
| - 🤖 Agent Monitor | ----------------------------------------------------------------------------- |
| - 👤 Human Review  | [Carbon Tile Row / DataTables / Multi-Agent Step View / Form Panels]          |
| - 📜 Audit Trail   |                                                                               |
| - ⚙️ System Config |                                                                               |
+----------------------------------------------------------------------------------------------------+
```

---

## 2. Five Core Enterprise Application Screens

### Screen A: Supervisor Dashboard
* **Metrics Header:** Real-time KPI summary tiles (Total Complaints, Active P1 Cases, Approvals Pending, Vulnerable Complainants, SLA Breach Risks, Mean Handling Time).
* **Charts:** Complaints by Category (Bar), Priority Distribution (Donut), Multi-Agent SLA Performance (Line).
* **Live Action Queue:** P1 Urgent cases needing supervisor attention.

### Screen B: Complaint Management Registry
* **Carbon DataTable:** Filterable and searchable table with pagination, sorting, status badges (`NEW`, `TRIAGED`, `INVESTIGATING`, `PENDING_APPROVAL`, `RESOLVED`, `CLOSED`), priority tags (`P1`, `P2`, `P3`), and vulnerability indicators.
* **Detail Modal/Drawer:** Full complaint transcript, customer demographic card, account overview, and SLA countdown timer.

### Screen C: Agent Execution Monitor
* **Interactive Multi-Agent Flow Pipeline:** Step-by-step telemetry visualization for `Triage Agent`, `Evidence Agent`, `Policy Agent`, and `Draft Agent`.
* **Telemetry Panels:** Input JSON payload, output structured JSON, execution latency (ms), confidence score, Context Studio knowledge references, and MCP tool invocations.

### Screen D: Human Review & Decision Panel (HITL)
* **Approval Decision Queue:** Cases flagged by deterministic guardrails (Vulnerable customers, Redress > £150, Legal escalation, or Low confidence).
* **Action Workspace:**
  * Side-by-side comparison of complaint narrative, harvested evidence, and Policy Agent recommendation.
  * Direct action buttons: **Approve Resolution**, **Override Redress** (requires mandatory text justification), **Request Re-Investigation**, **Escalate to Legal/Executive**.

### Screen E: Audit Trail & Compliance Timeline
* **Carbon Timeline / Structured Audit Table:** Cryptographically linked chronological log of all lifecycle events (`INTAKE`, `AGENT_EXECUTION`, `TOOL_INVOCATION`, `POLICY_RETRIEVAL`, `SUPERVISOR_OVERRIDE`, `CUSTOMER_DISPATCH`).
