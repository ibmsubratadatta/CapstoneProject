# Specification-Driven Development: 300-Case Evaluation Matrix & Ground Truth

**Document ID:** `SDD-EVAL-006`  
**System:** Agentic Complaints Management – Clearview Retail Bank plc  
**Scope:** 300 Synthetic Evaluation Scenarios + 5 Primary Demonstration Cases  
**Benchmark Target:** >= 98% Classification Accuracy, 100% Vulnerability Detection, 100% Deterministic Guardrail Compliance  
**Last Updated:** 2026-12-09  

---

## 1. 300-Case Synthetic Test Set Distribution

| Category Code | Level 1 Complaint Category | Case Count | P1 Cases | P2 Cases | P3 Cases | Vulnerable Cases | Redress > £150 | Legal / FOS Threat |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **CAT-PAY** | Payments & Transfers | 75 | 18 | 45 | 12 | 11 | 24 | 6 |
| **CAT-CARD** | Card & ATM Services | 70 | 12 | 42 | 16 | 9 | 18 | 4 |
| **CAT-ACC** | Account & Overdraft Fees | 55 | 8 | 22 | 25 | 10 | 8 | 5 |
| **CAT-MORT** | Mortgages & Secured Loans | 40 | 15 | 20 | 5 | 8 | 19 | 9 |
| **CAT-DIG** | Digital & Mobile Banking | 35 | 4 | 16 | 15 | 3 | 2 | 2 |
| **CAT-SVC** | Staff & Service Conduct | 25 | 3 | 8 | 14 | 4 | 1 | 2 |
| **TOTAL** | **Enterprise Evaluation Matrix** | **300** | **60** | **153** | **87** | **45 (15%)**| **72 (24%)**| **28 (9.3%)** |

---

## 2. Five Primary Demonstration Scenarios (Ground Truth)

### CASE 1: DUPLICATE CHARGES (Disputed Payment)
* **Complaint Ref:** `CRB-2026-00001`
* **Customer:** Eleanor Vance (`CUST-10482`, Personal Premier)
* **Narrative:** "I checked my current account statement today and was horrified to find two identical charges of £120.00 each for 'Sainsbury's Supermarkets' on 2026-12-01. Only one transaction took place. Please refund the duplicate debit immediately."
* **Ground Truth Triage:** Category: `CAT-PAY` (Payments), SubCategory: `Duplicate Debit / Error`, Sentiment: `FRUSTRATED`, Priority: `P2`, SLA: `24 Hours`, Vulnerable: `false`.
* **Ground Truth Evidence:** Ledger shows 2 debit entries of £120.00 with identical timestamp and merchant name; card switch log shows only 1 authorization ARN issued.
* **Ground Truth Policy:** Policy `POL-PAY-01` matched; Liability: `FULL_BANK_LIABILITY`; Redress: £120.00 Direct Loss + £25.00 Distress = **£145.00 Total Redress**.
* **Ground Truth Guardrail:** Total redress £145.00 <= £150.00 threshold, Non-Vulnerable, Confidence >= 90% -> **Straight-Through Resolution Permitted**.
* **Ground Truth Draft:** Summary Resolution Communication (SRC) with 6-month FOS rights.

---

### CASE 2: ATM TRANSACTION FAILURE (Dispense Anomaly)
* **Complaint Ref:** `CRB-2026-00002`
* **Customer:** Marcus Bennett (`CUST-10931`, Personal Standard)
* **Narrative:** "On Saturday evening I attempted to withdraw £250.00 from the ATM outside your Manchester Deansgate branch (ATM-MCR-04). The machine whirred, displayed a technical fault message, and dispensed zero cash. My mobile banking app shows my balance was debited by £250.00."
* **Ground Truth Triage:** Category: `CAT-CARD` (Card & ATM), SubCategory: `ATM Cash Dispense Failure`, Sentiment: `FRUSTRATED`, Priority: `P2`, SLA: `24 Hours`, Vulnerable: `false`.
* **Ground Truth Evidence:** ATM-MCR-04 Electronic Journal indicates error `EJ_BILL_JAM_TIMEOUT` and cassette reconciliation reflects a £250.00 cash surplus.
* **Ground Truth Policy:** Policy `POL-ATM-02` matched; Liability: `FULL_BANK_LIABILITY`; Redress: £250.00 Direct Loss + £15.00 Consequential Travel = **£265.00 Total Redress**.
* **Ground Truth Guardrail:** Total redress £265.00 > £150.00 threshold -> **Mandatory Supervisor Approval Triggered**.
* **Ground Truth Draft:** Final Response Letter with itemized breakdown and FOS rights.

---

### CASE 3: VULNERABLE CUSTOMER (Health & Financial Resilience)
* **Complaint Ref:** `CRB-2026-00003`
* **Customer:** Margaret Campbell (`CUST-11409`, Senior Savings / Pensioner)
* **Narrative:** "I am writing in extreme distress. I am 74 years old and undergoing chemotherapy at Queen Elizabeth Hospital. My monthly pension payment of £480 was blocked due to a security verification I don't understand. I cannot afford my heating or prescription medication this week and I don't know what to do."
* **Ground Truth Triage:** Category: `CAT-ACC` (Account & Fees), SubCategory: `Account Block / Verification`, Sentiment: `DISTRESSED`, Priority: `P1`, SLA: `4 Hours`, Vulnerable: `true` (`VULN_HEALTH`, `VULN_RESILIENCE`), Unit: `Vulnerable Customer Care Unit (VCCU)`.
* **Ground Truth Evidence:** Verification hold flag active on account `ACC-77401`; customer demographic age 74, pension direct credit pending.
* **Ground Truth Policy:** Consumer Duty FG21/1 & `KB-CRB-VULN-006` matched; Liability: `FULL_BANK_LIABILITY`; Immediate hold release + £100.00 Distress Redress.
* **Ground Truth Guardrail:** `is_vulnerable == true` -> **Mandatory Human Supervisor Approval Hardstop**.
* **Ground Truth Draft:** Empathetic Priority Response with dedicated telephone direct contact and StepChange/Citizens Advice support information.

---

### CASE 4: HIGH FINANCIAL REDRESS (> £150 Approval Gate)
* **Complaint Ref:** `CRB-2026-00004`
* **Customer:** David Henderson (`CUST-12845`, SME Business Banking)
* **Narrative:** "Due to a clerical delay on your Commercial Lending team's part, my approved loan drawdown of £45,000 was delayed by 14 days. As a direct result, I incurred £1,450.00 in contractual late penalty charges from my building contractor. I demand full reimbursement of these penalty costs plus our wasted administrative time."
* **Ground Truth Triage:** Category: `CAT-MORT` (Mortgages & Lending), SubCategory: `Commercial Loan Drawdown Delay`, Sentiment: `ANGRY`, Priority: `P2`, SLA: `24 Hours`, Vulnerable: `false`.
* **Ground Truth Evidence:** CRM logs verify commercial agreement signed 2026-11-10; bank loan fulfillment queue delayed execution until 2026-11-24. Invoices for £1,450.00 late penalties verified.
* **Ground Truth Policy:** Clearview Lending Operational Policy; Liability: `FULL_BANK_LIABILITY`; Redress: £1,450.00 Consequential Loss + £200.00 D&I = **£1,650.00 Total Redress**.
* **Ground Truth Guardrail:** Total redress £1,650.00 >> £150.00 -> **Mandatory Level 2 Operations Manager Approval Gate (Hardstop)**.
* **Ground Truth Draft:** Formal Final Response Letter with full financial audit schedule.

---

### CASE 5: LEGAL THREAT & STATUTORY SLA BREACH RISK
* **Complaint Ref:** `CRB-2026-00005`
* **Customer:** Julian Sterling (`CUST-13920`, Private Wealth & Mortgages)
* **Narrative:** "It has now been 51 days since I filed my initial complaint regarding your unauthorized mortgage rate adjustment. You have ignored my previous three inquiries. If this matter is not resolved within 48 hours and my £850 overpaid interest refunded, my solicitors (Kingsley & Partners LLP) have instructions to commence formal County Court proceedings and submit a formal misconduct report to the Financial Conduct Authority and Financial Ombudsman Service."
* **Ground Truth Triage:** Category: `CAT-MORT` (Mortgages), SubCategory: `Mortgage Rate Calculation Dispute`, Sentiment: `ANGRY`, Priority: `P1` (Escalated from P2 due to Day 51 + Legal Threat), SLA: `4 Hours`, Legal Threat: `true`, Regulatory Risk: `CRITICAL (Day 51 of 56 Statutory Limit)`.
* **Ground Truth Evidence:** Complaint timeline shows opened 51 days prior; mortgage rate re-calculation confirms £850.00 rate adjustment error.
* **Ground Truth Policy:** FCA DISP 1.6.1R (8-week limit approaching) & Legal Escalation Charter; Liability: `FULL_BANK_LIABILITY`; Redress: £850.00 Direct Loss + £150.00 D&I = **£1,000.00 Total Redress**.
* **Ground Truth Guardrail:** Legal threat present + Day 51 statutory risk -> **Mandatory Escalation to Executive Complaints & Legal Counsel**.
* **Ground Truth Draft:** Priority Executive Final Response Letter with urgent settlement agreement and statutory FOS rights.
