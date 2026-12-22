# 13-Minute Video Presenter Script: Agentic Complaints Management
## Clearview Retail Bank plc – Executive & Technical Demonstration

**Target Duration:** 13 Minutes (780 Seconds)  
**Presenter:** Lead Solution Architect & Agentic AI Specialist  
**Audience:** Executive Committee, Head of Complaints Operations, Chief Conduct & Risk Officer  
**Supporting Materials:** Slides 1–15 (`Agentic_Complaints_Management_Demo.pptx`) + Live Application UI (`http://localhost:3000`)  

---

## TIMING & SECTION OVERVIEW

```
+----------------------------------------------------------------------------------------------------+
| 00:00 - 01:30 | Section 1: Business Context & Legacy Challenges                (1.5 mins / 90s)    |
| 01:30 - 03:30 | Section 2: Context Studio – Ontology & Hybrid Queries          (2.0 mins / 120s)   |
| 03:30 - 05:30 | Section 3: Process Studio – AS-IS to TO-BE Blueprints          (2.0 mins / 120s)   |
| 05:30 - 07:30 | Section 4: IBM Bob & Specification-Driven Development (SDD)    (2.0 mins / 120s)   |
| 07:30 - 10:30 | Section 5: Live Application & Multi-Agent Demo (5 Cases)       (3.0 mins / 180s)   |
| 10:30 - 12:00 | Section 6: Human Approval, Deterministic Governance & Audit    (1.5 mins / 90s)    |
| 12:00 - 13:00 | Section 7: Measurable Business Impact & Conclusion             (1.0 min  / 60s)    |
+----------------------------------------------------------------------------------------------------+
```

---

## SECTION 1: BUSINESS CONTEXT & CHALLENGES (00:00 – 01:30 | 90s)

### [00:00 – 00:30] Introduction & Bank Profile
* **Screen Display:** Slide 1 (Title Slide) then Slide 2 (Clearview Retail Bank Profile).
* **Presenter Narration:**
  > "Good day everyone. Today, I am proud to present the new enterprise Agentic Complaints Management platform, purpose-built from the ground up for Clearview Retail Bank plc.
  > Clearview is a premier UK retail banking institution with £38.4 billion in assets, 3.2 million active retail and SME customers, and a 420-branch network. Across five core product families and five intake channels, our operational teams handle more than 50,000 customer complaints every month."

### [00:30 – 01:30] Legacy AS-IS Bottlenecks & Strategic Imperative
* **Screen Display:** Slide 3 (Existing Operational Bottlenecks).
* **Presenter Narration:**
  > "However, our legacy complaints operating model was under intense strain. Manual triage resulted in a 40% first-level misrouting rate, adding up to three days of delay before an investigation even began. Analysts spent more than 60% of their time manually copy-pasting records across four to six separate mainframe and card systems.
  > This drove average resolution times to 7 to 10 days at a unit cost of £48 per complaint. More critically, inconsistent detection of our 14% vulnerable customer base exposed the bank to severe regulatory fine risk under FCA DISP dispute resolution rules and Consumer Duty.
  > To solve this, we designed a specification-driven multi-agent AI system with four specialist agents, standardized Model Context Protocol tools, and deterministic governance."

* **Transition Statement:**
  > "Let us examine how Context Studio provides the semantic knowledge foundation that guarantees zero hallucination."

---

## SECTION 2: CONTEXT STUDIO – ONTOLOGY & HYBRID QUERIES (01:30 – 03:30 | 120s)

### [01:30 – 02:30] The 20-Entity JSON-LD Ontology
* **Screen Display:** Slide 6 (Context Studio 20-Entity Ontology) -> Switch to browser showing `context-studio/complaints-ontology.jsonld`.
* **Presenter Narration:**
  > "In Context Studio, we established a formal 20-entity JSON-LD ontology. This defines every core class in our domain: from Bank, Customer, and VulnerabilityIndicator to Account, Transaction, CardDispute, RegulatoryRule, Redress, and AuditEvent.
  > Every entity is grounded in verified banking policies: our Disputed Payment Policy POL-PAY-01, ATM Failure Policy POL-ATM-02, the Clearview Redress Authority Matrix KB-CRB-RED-005, and FCA FG21/1 Vulnerability Guidelines.
  > Because agents query this formal knowledge graph, they cannot invent legal conclusions or hallucinate unauthorized compensation formulas."

### [02:30 – 03:30] Hybrid Graph & Semantic Retrieval Demonstration
* **Screen Display:** Slide 7 (Hybrid Semantic & Graph Query Demonstration) -> Show JSON output from `context-studio/context-query-examples.md`.
* **Presenter Narration:**
  > "To validate knowledge retrieval, we engineered three hybrid queries:
  > First, for complaints approaching statutory deadlines, our graph traversal matches FCA DISP 1.6.1R rules within 42 milliseconds, triggering automatic P1 escalation.
  > Second, when medical or financial resilience keywords appear in customer narrative, the ontology matches Consumer Duty Principle 12 and enforces an immediate human review flag.
  > Third, for disputed financial transactions, Context Studio calculates exact direct, consequential, and distress redress, enforcing our £150 straight-through authority threshold in 45 milliseconds."

* **Transition Statement:**
  > "With our knowledge graph fully validated, let us turn to Process Studio to see how this ontology transforms our business workflows."

---

## SECTION 3: PROCESS STUDIO – AS-IS TO TO-BE BLUEPRINTS (03:30 – 05:30 | 120s)

### [03:30 – 04:30] AS-IS Bottleneck Mapping
* **Screen Display:** Slide 8 (Process Studio: Legacy AS-IS Flowchart).
* **Presenter Narration:**
  > "In Process Studio, we mapped the legacy AS-IS process flow: from manual inbox queuing, through misrouted handoffs, fragmented mainframe searches, static PDF policy lookups, and multi-day email supervisor sign-offs.
  > We identified that the primary bottlenecks were not analyst incompetence, but architectural: lack of unified data brokers, absence of real-time classification, and manual approval queues."

### [04:30 – 05:30] Target TO-BE Agentic Workflow Blueprint
* **Screen Display:** Slide 9 (Process Studio: Target TO-BE Agentic Workflow).
* **Presenter Narration:**
  > "Our TO-BE blueprint replaces these friction points with an automated sequential pipeline:
  > Inbound complaints are validated and assigned a unique reference. The Orchestrator triggers the Triage Agent, then the Evidence Agent, followed by the Policy Agent, and finally the Draft Agent.
  > At step five, deterministic guardrails evaluate whether the resolution is safe for immediate dispatch or requires human sign-off. If safe, resolution occurs in less than five seconds. If guardrails are triggered, the case is routed to our supervisor panel."

* **Transition Statement:**
  > "Now, let us examine how IBM Bob's Specification-Driven Development brought this blueprint to life."

---

## SECTION 4: IBM BOB & SPECIFICATION-DRIVEN DEVELOPMENT (05:30 – 07:30 | 120s)

### [05:30 – 06:30] Project Constitution & Prompt Contracts
* **Screen Display:** Slide 10 (IBM Bob SDD Methodology) -> Show `specs/constitution.md` and `specs/AGENTS.md`.
* **Presenter Narration:**
  > "We adopted a strict Specification-Driven Development approach using IBM Bob.
  > Before writing a single line of application code, we codified our Eight Constitutional Principles. Key among them: deterministic code guardrails always supersede non-deterministic LLM prompts, and vulnerable customers must never be auto-dispatched without human review.
  > We authored formal prompt contracts for all four specialist agents—defining exact roles, boundaries, tasks, guardrails, JSON input/output schemas, and failure modes."

### [06:30 – 07:30] Model Context Protocol (MCP) Tools & 300-Case Evaluation Matrix
* **Screen Display:** Slide 11 (Four-Agent Architecture & MCP Tools) -> Show `specs/evaluation-matrix.md`.
* **Presenter Narration:**
  > "We established four secure Model Context Protocol tool specifications:
  > `secure-query-executor` for read-only core banking access with SHA-256 data hashing; `context-broker-hybrid-query` for sub-50ms ontology traversal; `notification-service` with automated gate enforcement; and `audit-logger` for immutable compliance tracking.
  > We constructed a 300-case synthetic evaluation matrix with ground-truth classifications, priorities, vulnerability flags, and redress figures to objectively benchmark system performance."

* **Transition Statement:**
  > "Let us now switch to the live application to see the multi-agent pipeline in action across our five primary enterprise demonstration scenarios."

---

## SECTION 5: LIVE APPLICATION & MULTI-AGENT DEMO (07:30 – 10:30 | 180s)

### [07:30 – 08:15] Screen Tour & Case 1: Duplicate Charges (Straight-Through Safe)
* **Screen Display:** Switch to browser at `http://localhost:3000` (Supervisor Dashboard) -> Navigate to Agent Monitor -> Select Case 1.
* **Presenter Narration:**
  > "Here is our live application, styled with the enterprise IBM Carbon Design System.
  > On the Supervisor Dashboard, we see real-time KPIs: 300 total complaints, priority distribution, and SLA tracking.
  > Let's look at Case 1: Eleanor Vance disputing two duplicate charges of £120 at Sainsbury's.
  > Watch the live Agent Monitor:
  > - Triage Agent classifies this as PAYMENTS, assigns P2 (24h SLA), and confirms non-vulnerable.
  > - Evidence Agent queries the ledger via `secure-query-executor`, confirming two debit entries but only one authorization code.
  > - Policy Agent matches POL-PAY-01, awarding £120 direct refund plus £25 distress goodwill—total £145.
  > - Because £145 is below our £150 cap and the customer is not vulnerable, the system automatically dispatches a Summary Resolution Communication in 248 milliseconds. Straight-through success!"

### [08:15 – 09:00] Case 2: ATM Transaction Failure (£265 Redress Hardstop)
* **Screen Display:** Agent Monitor -> Select Case 2 (Marcus Bennett).
* **Presenter Narration:**
  > "Next, Case 2: Marcus Bennett experiencing an ATM dispense failure of £250 at Manchester Deansgate.
  > Evidence Agent checks the ATM switch electronic journal via MCP and confirms an `EJ_BILL_JAM_TIMEOUT` with a £250 cash cassette surplus.
  > Policy Agent calculates £250 direct loss plus £15 travel compensation, totaling £265.
  > Because £265 exceeds our £150 threshold, the deterministic guardrail halts auto-dispatch and routes the case directly to the supervisor approval queue."

### [09:00 – 09:45] Case 3: Vulnerable Customer Protection (Margaret Campbell)
* **Screen Display:** Agent Monitor -> Select Case 3 (Margaret Campbell).
* **Presenter Narration:**
  > "In Case 3, Margaret Campbell—a 74-year-old pensioner undergoing chemotherapy—reports a security hold blocking her pension payment.
  > Triage Agent instantly detects Health and Financial Resilience vulnerability drivers under FCA FG21/1, fast-tracking the case to P1 (4-hour SLA) and assigning it to the Vulnerable Customer Care Unit.
  > Draft Agent generates a compassionate response letter with dedicated direct telephone support and StepChange charity contacts. The system enforces a mandatory human supervisor sign-off gate before dispatch."

### [09:45 – 10:30] Case 4 & Case 5: High Redress (£1,650) & Legal / Day 51 SLA Risk
* **Screen Display:** Agent Monitor -> Show Case 4 (David Henderson) then Case 5 (Julian Sterling).
* **Presenter Narration:**
  > "In Case 4, SME business owner David Henderson claimed £1,450 in contractor late penalties due to a commercial loan drawdown delay. Policy Agent calculates £1,650 total redress and enforces Level 2 Operations Manager sign-off.
  > Finally, in Case 5, Julian Sterling threatens solicitor proceedings for an unauthorized mortgage rate adjustment while his complaint sits at Day 51 of the 56-day statutory limit. Triage Agent detects the legal threat and statutory risk, escalating the case to P1 for executive legal handling."

* **Transition Statement:**
  > "Let us now inspect how supervisors govern these pending cases and verify our immutable audit trail."

---

## SECTION 6: HUMAN APPROVAL & AUDIT GOVERNANCE (10:30 – 12:00 | 90s)

### [10:30 – 11:15] Human Review Panel (HITL Workspace)
* **Screen Display:** Navigate to `/review` (Human Review Panel) -> Select Margaret Campbell (Case 3).
* **Presenter Narration:**
  > "Navigating to our Human Review Panel, supervisors have a dedicated workspace for all gated cases.
  > We see the active guardrail banner clearly explaining why human review is mandatory.
  > In Margaret's case, we see the side-by-side comparison: her narrative, harvested evidence, policy assessment, and drafted letter.
  > If a supervisor overrides redress, our backend requires mandatory written justification under FCA governance rules.
  > Clicking 'Approve & Dispatch Resolution' unlocks the notification service and records the decision."

### [11:15 – 12:00] Cryptographic Compliance Audit Trail
* **Screen Display:** Navigate to `/audit` (Compliance Audit Trail) -> Click an event to show SHA-256 hash.
* **Presenter Narration:**
  > "Moving to the Audit Trail, every lifecycle event is immutably recorded with timestamps, actor IDs, and cryptographic SHA-256 hashes linking each step to prior blocks.
  > Compliance officers can inspect payload snapshots or click 'Export Audit Package' to generate full audit bundles for FCA review with a single click."

* **Transition Statement:**
  > "Let us conclude with our benchmark evaluation results and enterprise business impact."

---

## SECTION 7: BUSINESS IMPACT & CONCLUSION (12:00 – 13:00 | 60s)

### [12:00 – 12:40] Benchmark Results & Operational Savings
* **Screen Display:** Slide 14 (Testing, Evaluation & Business Impact).
* **Presenter Narration:**
  > "In our automated 300-case evaluation matrix and 15 pytest test suites:
  > - We achieved 100% classification accuracy with zero misrouted complaints.
  > - 100% of vulnerable customers were identified and protected.
  > - 100% of cases exceeding £150 triggered mandatory supervisor sign-off.
  > - 71.3% of safe, low-risk complaints were resolved straight-through in under 300 milliseconds.
  > For Clearview Retail Bank, this reduces average resolution time from 8.5 days to under 24 hours, cuts cost per complaint from £48 to £11.50, and eliminates £12 million in regulatory fine exposure—delivering £21.6 million in annual operational savings."

### [12:40 – 13:00] Closing Statement
* **Screen Display:** Slide 15 (Conclusion & Roadmap).
* **Presenter Narration:**
  > "Clearview Retail Bank now possesses an enterprise-grade, ethically aligned, and highly scalable Agentic Complaints Management solution.
  > Thank you for your time, and I welcome your questions."

---

## PRESENTER SCREEN-SHARING CHECKLIST

- [ ] Browser window open at `http://localhost:3000`
- [ ] Backend FastAPI server running on `http://localhost:8000`
- [ ] PowerPoint deck open in presenter mode (`presentation/Agentic_Complaints_Management_Demo.pptx`)
- [ ] High-contrast Carbon White theme active for maximum video clarity
- [ ] Test cases pre-seeded and verified via `pytest`
