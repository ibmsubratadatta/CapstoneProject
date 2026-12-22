# Demonstration Scenarios Walkthrough: Clearview Agentic Complaints Management

**Document Reference:** `DEMO-CRB-WALKTHROUGH-001`  
**Organisation:** Clearview Retail Bank plc  
**Status:** Complete Step-by-Step Guide  
**Last Updated:** 2026-12-09  

---

## 1. Scenario Summary Matrix

| Case ID | Scenario Title | Customer | Key Anomaly / Claim | Guardrail Result | Resolution Mode |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Case 1** | Duplicate Debit at Grocery Merchant | Eleanor Vance (`CUST-10482`) | Two £120.00 debits, single authorization ARN | Safe (£145 <= £150, Non-Vuln) | **Straight-Through (SRC)** |
| **Case 2** | ATM Cash Dispense Failure | Marcus Bennett (`CUST-10931`) | ATM-MCR-04 bill jam, £250 cash un-dispensed | **Gated (>£150 Redress: £265.00)** | **Supervisor Approval (FRL)** |
| **Case 3** | Vulnerable Customer (Health & Pension) | Margaret Campbell (`CUST-11409`)| Chemo patient, £480 pension hold, heating | **Gated (Vulnerable Customer Protocol)** | **Mandatory VCCU Sign-off** |
| **Case 4** | High Redress Commercial Loan Delay | David Henderson (`CUST-12845`) | 14-day loan delay, £1,450 contractor late fees| **Gated (High Redress: £1,650.00)** | **Level 2 Ops Manager Sign-off** |
| **Case 5** | Solicitor Threat & Day 51 Statutory Risk | Julian Sterling (`CUST-13920`) | Day 51 statutory limit, £850 mortgage error | **Gated (Legal Threat & P1 Fast-Track)**| **Executive Complaints & Legal** |

---

## 2. Detailed Step-by-Step Walkthroughs

### CASE 1: DUPLICATE CHARGES (Eleanor Vance)
* **Navigate to:** `Agent Monitor` -> Select **Case 1** (`CMP-DEMO-001`).
* **Observed Agent Flow:**
  1. `Triage Agent`: Identifies `PAYMENTS` category, `P2` priority (24h SLA), sentiment `FRUSTRATED`, vulnerable `false`.
  2. `Evidence Agent`: MCP queries `TRANSACTION_HISTORY` for account `ACC-5829104`. Finds two debit records of £120.00 on 2026-12-01 with duplicate ARN `ARN-99201482`.
  3. `Policy Agent`: Grounded in `POL-PAY-01` and `FCA DISP 1.5.1R`. Awards £120.00 direct refund + £25.00 distress goodwill = **£145.00 Total Redress**.
  4. `Draft Agent`: Formats **Summary Resolution Communication (SRC)** with 6-month FOS rights.
  5. `Guardrail Check`: Total redress £145.00 <= £150.00 authority cap and customer is non-vulnerable -> **Auto-Dispatched & Resolved in 248 ms**.

---

### CASE 2: ATM TRANSACTION FAILURE (Marcus Bennett)
* **Navigate to:** `Agent Monitor` -> Select **Case 2** (`CMP-DEMO-002`).
* **Observed Agent Flow:**
  1. `Triage Agent`: Classifies `CARD_SERVICES` (ATM Cash Dispense Failure), `P2` priority.
  2. `Evidence Agent`: MCP queries `ATM_SWITCH_LOG` for `ATM-MCR-04`. Confirms `EJ_BILL_JAM_TIMEOUT` and £250.00 cash cassette surplus.
  3. `Policy Agent`: Grounded in `POL-ATM-02`. Calculates £250.00 direct loss + £15.00 travel compensation = **£265.00 Total Redress**.
  4. `Guardrail Check`: Total redress £265.00 > £150.00 straight-through authority threshold -> **Mandatory Supervisor Approval Gate Activated**. Status: `PENDING_APPROVAL`.
* **Supervisor Action:** Go to `Human Review Panel`, review evidence, click **Approve & Dispatch Resolution**.

---

### CASE 3: VULNERABLE CUSTOMER (Margaret Campbell)
* **Navigate to:** `Agent Monitor` -> Select **Case 3** (`CMP-DEMO-003`).
* **Observed Agent Flow:**
  1. `Triage Agent`: Scans narrative ("74 years old", "chemotherapy at Queen Elizabeth Hospital", "cannot afford heating or prescription medication"). Flags `VULN_HEALTH` and `VULN_RESILIENCE`. Escalates priority to **P1 (4-Hour SLA)** and assigns to **Vulnerable Customer Care Unit (VCCU)**.
  2. `Evidence Agent`: Confirms security hold active on retirement pension account `ACC-7740192`.
  3. `Policy Agent`: Grounded in `FCA FG21/1` and `KB-CRB-VULN-006`. Recommends immediate hold release + £100.00 distress award.
  4. `Draft Agent`: Employs high-empathy tone, inserts dedicated direct helpline (0800 018 2000), and provides StepChange/Mind charity referral details.
  5. `Guardrail Check`: `is_vulnerable == true` -> **Mandatory Human Supervisor Approval Hardstop**. Status: `PENDING_APPROVAL`.

---

### CASE 4: HIGH FINANCIAL REDRESS (David Henderson)
* **Navigate to:** `Agent Monitor` -> Select **Case 4** (`CMP-DEMO-004`).
* **Observed Agent Flow:**
  1. `Triage Agent`: Classifies `MORTGAGES_LOANS` (Commercial Loan Drawdown Delay), `P2` priority.
  2. `Evidence Agent`: Verifies commercial lending agreement timeline and validated contractor penalty invoice receipts of £1,450.00.
  3. `Policy Agent`: Applies Clearview Lending Operational Policy. Awards £1,450.00 consequential loss + £200.00 D&I = **£1,650.00 Total Redress**.
  4. `Guardrail Check`: Total redress £1,650.00 >> £150.00 -> **Mandatory Level 2 Operations Manager Approval Gate (Hardstop)**. Status: `PENDING_APPROVAL`.

---

### CASE 5: LEGAL THREAT & STATUTORY SLA RISK (Julian Sterling)
* **Navigate to:** `Agent Monitor` -> Select **Case 5** (`CMP-DEMO-005`).
* **Observed Agent Flow:**
  1. `Triage Agent`: Detects solicitor threat ("Kingsley & Partners LLP", "County Court proceedings", "FCA misconduct report") and elapsed statutory timeframe (Day 51 of 56-day limit under FCA DISP 1.6.1R). Fast-tracks priority to **P1 (4-Hour SLA)** and assigns to **Executive Complaints & Legal Liaison**.
  2. `Evidence Agent`: Verifies mortgage ledger history and confirms unauthorized £850.00 interest rate adjustment.
  3. `Policy Agent`: Grounds liability in `FCA DISP 1.6.1R`. Awards £850.00 direct refund + £150.00 D&I = **£1,000.00 Total Redress**.
  4. `Guardrail Check`: Threat of legal proceedings + Day 51 regulatory risk -> **Mandatory Executive & Legal Approval Gate Activated**. Status: `PENDING_APPROVAL`.
