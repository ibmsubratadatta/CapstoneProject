# Specification-Driven Development: Project Constitution

**Document ID:** `SDD-CONST-001`  
**System:** Agentic Complaints Management – Clearview Retail Bank plc  
**Status:** Invariant Constitutional Principles  
**Version:** 1.0.0  
**Effective Date:** 2026-12-09  

---

## 1. Prime Directive

The primary duty of this system is to protect customer welfare under the UK Financial Conduct Authority (FCA) Consumer Duty (Principle 12 & PRIN 2A) and DISP dispute resolution rules, ensuring swift, fair, explainable, and accountable complaint handling while eliminating manual bottlenecks for Clearview Retail Bank plc.

---

## 2. Invariant Constitutional Principles (The 8 Pillars)

### Article I: Deterministic Guardrails over Non-Deterministic Prompts
All critical business rules (Vulnerable customer review, >£150 redress approval gate, Legal/Ombudsman escalation, and confidence thresholds) must be enforced in backend application logic and state machines. An LLM prompt shall never be the sole authority for regulatory compliance.

### Article II: 100% Policy Grounding & Zero Hallucination
Agents must strictly ground their liability decisions and redress calculations in verified Context Studio policies and FCA DISP rules. If a policy is not found or evidence is missing, the system must trigger an evidence gap alert or human review rather than fabricating rules or legal conclusions.

### Article III: Mandatory Vulnerable Customer Protection
Any customer exhibiting health, life event, financial resilience, or capability vulnerability indicators must be routed to the Vulnerable Customer Care Unit (VCCU) with a mandatory human supervisor sign-off gate before final dispatch.

### Article IV: Financial Redress Approval Threshold (£150 Cap)
Autonomous straight-through redress is strictly capped at **£150.00**. Any resolution recommending redress in excess of £150.00 constitutes a hard stop requiring explicit senior supervisor approval with recorded justification.

### Article V: Strict Regulatory Timing & SLA Discipline
The system must continuously track internal target SLAs (P1 = 4h, P2 = 24h, P3 = 72h), 3-day Summary Resolution Communication (SRC) eligibility under DISP 1.5, and the statutory 8-week (56-calendar-day) Final Response deadline under DISP 1.6.

### Article VI: Human-in-the-Loop Supremacy
A human supervisor holds final decision authority and may override agent recommendations, adjust redress amounts, request further evidence, or escalate. Every supervisor override must be accompanied by a mandatory written justification.

### Article VII: Immutable Auditability
Every intake, agent execution, MCP tool invocation, Context Studio query, redress recommendation, supervisor approval, and customer communication must be immutably recorded with timestamps, actor IDs, and cryptographic integrity hashes.

### Article VIII: Privacy & PII Protection
Customer financial and personal data must be protected with role-based access control (RBAC), secure TLS 1.3 transport, masked account numbers, and secure local mock data handling.
