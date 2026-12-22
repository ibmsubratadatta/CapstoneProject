# Process Studio: AS-IS Complaints Management Process & Bottleneck Analysis

**Process Reference:** `PRC-CRB-ASIS-01`  
**Organisation:** Clearview Retail Bank plc  
**Status:** Legacy Baseline  
**Analysis Date:** 2026-12-09  

---

## 1. AS-IS Process Flowchart

```mermaid
flowchart TD
    Start([Customer Expresses Dissatisfaction]) --> Intake[Manual Intake\n(Branch / Call Centre / Email / Form)]
    Intake --> Inbox[Shared Team Mailbox / Intake Queue]
    Inbox --> TriageManual[Manual 1st-Line Triage\n(Queue Clerk / Junior Admin)]
    
    TriageManual -->|40% Misrouting Rate| Misrouted[Misrouted to Wrong Team\n(+48 to 72 Hours Delay)]
    Misrouted --> ReTriage[Manual Re-Triage & Re-Queue]
    ReTriage --> TriageManual
    
    TriageManual -->|Correctly Routed| EvidenceManual[Manual Evidence Gathering\n(Analyst searches 4-6 legacy systems)]
    
    EvidenceManual --> PolicyManual[Manual Policy & Handbook Lookups\n(FCA DISP, Intranet PDFs, Redress Rules)]
    
    PolicyManual --> CalculateRedress[Manual Redress Calculation & Spreadsheet]
    
    CalculateRedress --> ApprovalManual{Redress > £100?}
    ApprovalManual -->|Yes| EmailApproval[Email Supervisor for Sign-Off\n(+24 to 48 Hours In-Box Delay)]
    ApprovalManual -->|No| DraftManual[Manual Letter Drafting in MS Word]
    EmailApproval --> DraftManual
    
    DraftManual --> PrintMail[Manual Print / Send Email]
    PrintMail --> LogSpreadsheet[Manual Audit Update in Excel / Legacy CRM]
    LogSpreadsheet --> End([Complaint Closed\n(Average 7-10 Days)])
```

---

## 2. AS-IS Step-by-Step Activity Breakdown

1. **Complaint Submission:** Inbound complaint received via branch paper form, telephony recording, generic email inbox, or basic webform.
2. **Manual Classification & Routing:** Intake clerk manually reads free-text email or notes, chooses one of 45 legacy complaint codes. **40% first-level misrouting** occurs due to ambiguous customer wording.
3. **Manual Evidence Gathering:** Complaints analyst logs into 4 to 6 separate core systems (Mainframe Current Accounts, Fiserv Card Platform, ATM Switch Journal, CRM Contact History, and Email Archive). Analysts spend **>60% of total handling time** manually copy-pasting data.
4. **Policy & DISP Investigation:** Analyst searches static PDF documents on internal SharePoint for applicable DISP rules and redress matrices. Inconsistent policy interpretations occur.
5. **Redress Sign-Off Delay:** Redress calculated manually on desktop spreadsheets. If redress exceeds £100, approval requests are emailed to supervisors, creating multi-day bottlenecks.
6. **Resolution Communication & Letter Drafting:** Analyst drafts customer letters from scratch or outdated templates. Customer tone is often legalistic and cold.
7. **Audit & Closure:** Closure codes manually keyed into legacy CRM. Incomplete audit logs expose the bank to FCA regulatory scrutiny.

---

## 3. AS-IS Operational Bottlenecks & Impact Metrics

| Metric / Dimension | AS-IS Baseline | Root Cause in Legacy Process | Target in TO-BE Agentic Solution |
| :--- | :--- | :--- | :--- |
| **First-Level Routing Accuracy** | **60%** (40% misrouted) | Human triage ambiguity and complex 45-code taxonomy | **> 98%** (Automated Triage Agent) |
| **Average End-to-End Resolution** | **7 – 10 Days** | Inter-departmental re-queuing and manual email sign-offs | **< 24 Hours** (P2) / **< 4 Hours** (P1) |
| **Evidence Gathering Time** | **> 60% of analyst time** | Siloed legacy databases without unified query broker | **< 2 Seconds** (MCP Automated Harvest) |
| **Average Cost Per Complaint** | **£48.00** | High human touch time across multiple junior/senior FTEs | **< £12.00** (Automated Agentic Core) |
| **Vulnerable Customer Oversight** | **Inconsistent** | Relies on manual agent intuition; high miss rate | **100% Deterministic Flagging & HITL** |
| **Regulatory Fine Exposure** | **£12,000,000** | DISP 8-week breach risks and missing audit trails | **£0.00** (Automated SLA Guardrails) |
