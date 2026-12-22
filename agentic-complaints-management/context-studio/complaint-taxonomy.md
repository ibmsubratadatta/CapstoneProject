# Context Studio: Complaint Taxonomy & Routing Hierarchy

**Document ID:** `KB-CRB-TAX-002`  
**Classification:** Enterprise Operational Standard  
**FCA Mapping:** DISP 1 Annex 1R Complaints Return Categories  
**Last Updated:** 2026-12-09  

---

## 1. Taxonomy Structure & Classification Logic

Clearview Retail Bank operates a two-tier complaint classification schema mapped directly to FCA DISP reporting obligations.

```
[Level 1: Category] 
   └── [Level 2: Subcategory]
         ├── Default Priority (P1, P2, P3)
         ├── Default SLA (Hours)
         ├── Statutory Timeline (SRC vs FRL)
         └── Assigned Specialist Unit
```

---

## 2. Master Taxonomy Matrix

| Category Code | Level 1 Category | Level 2 Subcategory | Typical Triggers & Keywords | Default Priority | Default SLA | Assigned Unit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **CAT-PAY** | **Payments & Transfers** | Duplicate Debit / Error | "charged twice", "duplicate charge", "double debit", "wrong amount transferred" | **P2** | 24 Hours | Payments Operations |
| **CAT-PAY** | Payments & Transfers | Delayed Faster Payment | "payment missing", "recipient not received", "BACS delay", "CHAPS stuck" | **P2** | 24 Hours | Payments Operations |
| **CAT-PAY** | Payments & Transfers | Unauthorised Transaction / APP Fraud | "fraud", "scam", "unauthorised", "money stolen", "push payment scam" | **P1** | 4 Hours | Fraud & Dispute Unit |
| **CAT-CARD** | **Card & ATM Services** | ATM Cash Dispense Failure | "ATM took money", "cash machine didn't dispense", "card retained", "short dispensed" | **P2** | 24 Hours | ATM & Card Operations |
| **CAT-CARD** | Card & ATM Services | Merchant Billing Dispute | "subscription cancelled but charged", "hotel overcharge", "flight refund rejected" | **P3** | 72 Hours | Card Services & Chargebacks |
| **CAT-CARD** | Card & ATM Services | Card Delivery / Renewal Failure | "new card not arrived", "PIN reminder expired", "card blocked at POS" | **P3** | 72 Hours | Card Services |
| **CAT-ACC** | **Account & Fees** | Unfair Overdraft Fee / Interest | "overdraft penalty", "fee reversal request", "unarranged overdraft fee" | **P3** | 72 Hours | Retail Accounts Support |
| **CAT-ACC** | Account & Fees | Account Block / Closure Notice | "account frozen", "cannot access salary", "closure letter", "funds locked" | **P1** | 4 Hours | Customer Conduct & Review |
| **CAT-MORT** | **Mortgages & Lending** | Rate Switch / Fix Delay | "mortgage offer expired", "rate fix delayed", "repayment calculation error" | **P2** | 24 Hours | Mortgages Specialist Unit |
| **CAT-MORT** | Mortgages & Lending | Forbearance & Repayment Distress | "cannot pay mortgage", "facing repossession", "arrears support", "payment holiday" | **P1** | 4 Hours | Forbearance & Vulnerable Team |
| **CAT-DIG** | **Digital Banking** | App Outage / Login Failure | "app crashing", "biometrics failing", "system down", "2FA SMS not received" | **P3** | 72 Hours | Digital Tech Support |
| **CAT-SVC** | **Staff & Service** | Branch Conduct / Misinformation | "staff rude", "misleading advice", "branch refused service", "long queue" | **P3** | 72 Hours | Customer Experience Team |

---

## 3. Priority & Routing Rules

1. **P1 Priority (4-Hour SLA Target):**
   * Any customer presenting **Vulnerability Indicators** with active financial detriment.
   * Fraud, account freeze, repossession threat, or immediate lack of access to basic living funds.
   * Explicit threats of **Litigation / Solicitors** or complaints already at Day 50+ of the 8-week statutory window.
   * Mandatory routing to: `Vulnerable Customer Care Unit` or `Executive Complaints & Legal Liaison`.

2. **P2 Priority (24-Hour SLA Target):**
   * Standard financial detriment (Duplicate debits, ATM failures, Direct Debit errors, Mortgage rate switch processing delays).
   * Eligible for **Summary Resolution Communication (SRC)** if resolved within 3 business days.

3. **P3 Priority (72-Hour SLA Target):**
   * Non-detriment service dissatisfaction, app usability feedback, fee query explanations, replacement card deliveries.
