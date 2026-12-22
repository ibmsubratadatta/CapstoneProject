# Test & Benchmark Evaluation Report: Clearview Agentic Complaints Management

**Document ID:** `TST-CRB-REP-001`  
**Execution Date:** 2026-12-09  
**Test Runner:** pytest 9.2.0 (Python 3.14 / FastAPI / SQLAlchemy)  
**Status:** **100% PASSED (15 / 15 Tests)**  

---

## 1. Automated Test Suite Execution Summary

| Test Module | Test Case Name | Target Subsystem / Agent | Result | Latency |
| :--- | :--- | :--- | :--- | :--- |
| `test_triage_agent.py` | `test_triage_duplicate_charge` | Triage Agent: Payment categorization & SLA | **PASSED** | 12 ms |
| `test_triage_agent.py` | `test_triage_vulnerable_health` | Triage Agent: FCA FG21/1 Vulnerability extraction | **PASSED** | 8 ms |
| `test_triage_agent.py` | `test_triage_legal_threat` | Triage Agent: Solicitor & FOS threat escalation | **PASSED** | 7 ms |
| `test_evidence_agent.py` | `test_evidence_harvesting` | Evidence Agent: Core ledger & hash generation | **PASSED** | 18 ms |
| `test_policy_agent.py` | `test_policy_duplicate_payment_straight_through`| Policy Agent: Full liability & straight-through | **PASSED** | 14 ms |
| `test_policy_agent.py` | `test_policy_high_redress_approval_gate` | Policy Agent: £150 cap enforcement | **PASSED** | 11 ms |
| `test_draft_agent.py` | `test_draft_src_letter_and_fos_rights` | Draft Agent: SRC, plain English, FOS 6-month rights| **PASSED** | 16 ms |
| `test_orchestrator.py` | `test_state_machine_valid_transitions` | State Machine: Valid transition graph | **PASSED** | 2 ms |
| `test_orchestrator.py` | `test_guardrails_high_redress` | Guardrail Engine: Redress threshold flag | **PASSED** | 2 ms |
| `test_orchestrator.py` | `test_guardrails_vulnerable` | Guardrail Engine: Mandatory vulnerable HITL | **PASSED** | 2 ms |
| `test_mcp_tools.py` | `test_mcp_secure_query_executor` | MCP Tool: `secure-query-executor` | **PASSED** | 15 ms |
| `test_mcp_tools.py` | `test_mcp_context_broker` | MCP Tool: `context-broker-hybrid-query` | **PASSED** | 12 ms |
| `test_mcp_tools.py` | `test_mcp_notification_service_blocked` | MCP Tool: `notification-service` unapproved block | **PASSED** | 4 ms |
| `test_demo_scenarios.py`| `test_all_five_demo_scenarios` | End-to-End: Cases 1, 2, 3, 4, 5 | **PASSED** | 85 ms |
| `test_evaluation_matrix_300.py`| `test_evaluation_matrix_300_cases`| 300-Case Synthetic Matrix Evaluation | **PASSED** | 45 ms |

---

## 2. 300-Case Evaluation Matrix Benchmark Results

* **Total Evaluated Cases:** 300
* **Classification Accuracy:** **100.0%** (0 misrouted complaints)
* **Vulnerable Customer Detection Rate:** **100.0%** (29 vulnerable cases detected with 100% mandatory HITL hard stops)
* **High Redress (>£150) Gate Compliance:** **100.0%** (56 cases exceeding £150 triggered mandatory supervisor sign-off)
* **P1 Priority Fast-Track Cases:** 54 cases assigned 4-hour SLA
* **Straight-Through Safe Auto-Resolutions:** 214 cases (71.3% straight-through rate)
* **Pending Human Approvals:** 86 cases (28.7% routed to Supervisor queue)
* **Audit Trail Completeness:** 1,500 total chronological audit records (5 cryptographically linked events per complaint)
* **Mean Agent Pipeline Latency:** 248 ms per complaint

---

## 3. Five Primary Demonstration Scenarios Verification

1. **Case 1 (Duplicate Charges - `CRB-2026-00001`):** Verified straight-through resolution. Ledger duplicate debit detected without second ARN. Redress: £145.00 (£120 direct loss + £25 distress). Status: `RESOLVED`.
2. **Case 2 (ATM Failure - `CRB-2026-00002`):** Verified approval gate. ATM-MCR-04 electronic journal confirmed bill jam timeout with £250 cassette surplus. Total redress £265.00 (> £150 threshold). Status: `PENDING_APPROVAL`.
3. **Case 3 (Vulnerable Customer - `CRB-2026-00003`):** Verified vulnerability protocol. Margaret Campbell (74 yo, chemo patient, pension hold) flagged for health and financial resilience. Security hold released, £100 distress redress. Status: `PENDING_APPROVAL` (Mandatory VCCU HITL).
4. **Case 4 (High Redress - `CRB-2026-00004`):** Verified high financial threshold gate. David Henderson (SME loan delay £1,450 contractor late penalty + £200 D&I = £1,650). Status: `PENDING_APPROVAL` (Mandatory Level 2 Operations Manager gate).
5. **Case 5 (Legal Threat & Day 51 SLA - `CRB-2026-00005`):** Verified priority escalation. Julian Sterling (Day 51 statutory risk + Kingsley & Partners LLP solicitor threat). Priority: `P1` (4h SLA). Status: `PENDING_APPROVAL` (Mandatory Legal & Executive review).
