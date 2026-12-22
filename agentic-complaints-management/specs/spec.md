# Specification-Driven Development: Comprehensive Technical Specification

**Document ID:** `SDD-SPEC-003`  
**System:** Agentic Complaints Management – Clearview Retail Bank plc  
**Status:** Approved Technical Specification  
**Version:** 1.0.0  
**Last Updated:** 2026-12-09  

---

## 1. System Context & Interface Specifications

### 1.1 Ingestion API
* **Endpoint:** `POST /api/v1/complaints/submit`
* **Request Body:**
  ```json
  {
    "customerId": "CUST-90214",
    "channel": "MOBILE_APP",
    "narrative": "I noticed two duplicate charges of £120.00 each on my statement for Sainsbury's on 2026-12-01. Please refund immediately.",
    "accountNumber": "ACC-5829104",
    "claimedDetrimentGbp": 120.00
  }
  ```
* **Response Body:**
  ```json
  {
    "complaintId": "CRB-2026-00142",
    "status": "PROCESSING",
    "submittedAt": "2026-12-09T12:00:00Z",
    "message": "Complaint registered and agentic workflow initiated."
  }
  ```

### 1.2 Agent Pipeline Runner API
* `POST /api/v1/complaints/{complaintId}/process`
  * Runs Orchestrator -> Triage -> Evidence -> Policy -> Draft sequentially.
  * Evaluates deterministic guardrails.
  * Emits status updates and writes compliance audit events.

### 1.3 Human Review API
* `POST /api/v1/review/{complaintId}/decision`
* **Request Body:**
  ```json
  {
    "decision": "APPROVE", 
    "approverUserId": "SUP-7701",
    "approverRole": "Senior Complaints Supervisor",
    "justification": "Verified ledger duplicate debit and approved £25 distress redress under POL-PAY-01.",
    "adjustedRedress": null
  }
  ```

---

## 2. Deterministic State Machine Specifications

```mermaid
stateDiagram-v2
    [*] --> INTAKE: Submit Complaint
    INTAKE --> TRIAGED: Triage Agent Completed
    TRIAGED --> EVIDENCE_GATHERED: Evidence Agent Harvested
    EVIDENCE_GATHERED --> POLICY_EVALUATED: Policy Agent Assessed
    POLICY_EVALUATED --> DRAFTED: Draft Agent Formatted
    
    DRAFTED --> PENDING_APPROVAL: Guardrail Triggered (Vulnerable / >£150 / Low Conf)
    DRAFTED --> RESOLVED: Straight-Through Safe (<=£150, Non-Vulnerable, >=90% Conf)
    
    PENDING_APPROVAL --> RESOLVED: Supervisor Approved / Redress Overridden
    PENDING_APPROVAL --> ESCALATED: Supervisor Escalated to Legal/Executive
    PENDING_APPROVAL --> EVIDENCE_GATHERED: Supervisor Re-Investigation Requested
    
    RESOLVED --> CLOSED: Customer Letter Dispatched & Audit Sealed
    ESCALATED --> CLOSED: Executive Resolution
    CLOSED --> [*]
```

---

## 3. Database Schema Specification (SQLAlchemy / Relational)

1. `complaints` table: `id`, `reference_number`, `customer_id`, `channel`, `narrative`, `category`, `sub_category`, `product`, `sentiment`, `priority`, `status`, `is_vulnerable`, `sla_target_hours`, `target_resolution_date`, `created_at`, `updated_at`.
2. `evidence_records` table: `id`, `complaint_id`, `evidence_type`, `source_system`, `payload_json`, `harvested_at`, `integrity_hash`.
3. `policy_decisions` table: `id`, `complaint_id`, `liability_outcome`, `liability_rationale`, `matched_policies_json`, `fca_clauses_json`, `direct_loss`, `consequential_loss`, `distress_inconvenience`, `total_redress`, `requires_approval`, `approval_reasons_json`, `confidence_score`.
4. `draft_packages` table: `id`, `complaint_id`, `resolution_type`, `salutation`, `summary_text`, `findings_text`, `redress_text`, `next_steps_text`, `full_letter_text`, `fos_included`, `audit_package_json`, `created_at`.
5. `approval_decisions` table: `id`, `complaint_id`, `decision`, `approver_id`, `approver_role`, `justification`, `original_redress`, `adjusted_redress`, `timestamp`.
6. `audit_events` table: `id`, `complaint_id`, `timestamp`, `event_type`, `actor`, `actor_type`, `action_taken`, `payload_json`, `integrity_hash`.
7. `mock_customers`, `mock_accounts`, `mock_transactions`, `mock_atm_logs`, `mock_card_disputes` tables: Grounding data store for synthetic evaluations.
