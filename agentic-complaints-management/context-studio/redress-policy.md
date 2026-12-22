# Context Studio: Clearview Redress & Remediation Policy

**Document ID:** `KB-CRB-RED-005`  
**Classification:** Enterprise Policy & Redress Matrix  
**Governance Authority:** Clearview Conduct Risk Committee  
**Last Updated:** 2026-12-09  

---

## 1. Principles of Fair Redress

Redress aims to put the customer in the position they would have been in had the error or failure not occurred (the "but for" test), aligned with FCA DISP 1.4.2R and Financial Ombudsman Service guidelines.

---

## 2. Redress Component Breakdown

$$\text{Total Redress} = \text{Direct Financial Loss} + \text{Consequential Financial Loss} + \text{Distress \& Inconvenience (D\&I)} + \text{Statutory Interest (8\% p.a. simple)}$$

1. **Direct Financial Loss:** Exact principal sum incorrectly debited, charged, or misapplied.
2. **Consequential Loss:** Reasonable expenses directly caused by bank failure (e.g., third-party late fees, unpaid cheque charges, certified postage).
3. **Distress & Inconvenience (D&I) Tiering:**
   * **Tier 1 (Nominal Inconvenience - £25 to £50):** Minor delay, administrative annoyance, easily rectifiable.
   * **Tier 2 (Moderate Distress - £50 to £150):** Repeated calls required, temporary cash shortage, brief account disruption.
   * **Tier 3 (Significant Distress - £150 to £500):** Impact on credit file, severe anxiety, prolonged delay, vulnerable customer affected.
   * **Tier 4 (Severe Detriment - £500+):** Threat of home repossession, critical medical payment failure, total loss of essential funds.

---

## 3. Financial Approval Authority Thresholds

```
[Agent Straight-Through Recommendation] 
   └── Redress <= £150.00 AND Customer != Vulnerable ──> Auto-Dispatch Allowed (Confidence >= 90%)
   
[Mandatory Human Review / Supervisor Sign-Off]
   ├── Redress > £150.00 ────────────────────────────> Mandatory Supervisor Approval Gate (Hardstop)
   ├── Vulnerable Customer Indicator Present ────────> Mandatory VCCU / Supervisor Approval
   ├── Legal / Litigation Threat ────────────────────> Mandatory Executive / Legal Approval
   └── Machine Confidence < 90% ─────────────────────> Mandatory Senior Analyst Review
```

| Authority Level | Role / System | Max Redress Approval Limit | Required Secondary Approver |
| :--- | :--- | :--- | :--- |
| **Level 0: Straight-Through AI** | Policy Agent (Automated) | **£150.00** | None (if confidence >= 90% and non-vulnerable) |
| **Level 1: Senior Analyst** | Complaints Officer | **£500.00** | Operational Team Lead |
| **Level 2: Team Supervisor** | Operations Manager | **£2,500.00** | Head of Complaints |
| **Level 3: Executive Committee** | Head of Conduct & CCO | **£25,000.00+** | Chief Financial Officer / Legal Counsel |
