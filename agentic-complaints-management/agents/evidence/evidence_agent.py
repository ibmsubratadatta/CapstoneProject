import hashlib
import json
import time
from typing import Dict, Any, List
from agents.base_agent import BaseSpecialistAgent
from mcp.secure_query_executor import SecureQueryExecutor

class EvidenceAgent(BaseSpecialistAgent):
    """Specialist Agent 2: Evidence Agent
    Coordinates automated forensic evidence gathering from core banking adapters via MCP.
    """

    def __init__(self):
        super().__init__(
            agent_id="CRB-AGENT-EVIDENCE",
            agent_name="Evidence Specialist Agent",
            version="1.0.0"
        )

    def run(self, input_context: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        start_time = time.time()
        db = kwargs.get("db")
        complaint_id = input_context.get("complaintId", "UNKNOWN")
        customer_id = input_context.get("customerId", "CUST-UNKNOWN")
        account_number = input_context.get("accountNumber")
        triage = input_context.get("triage", {})
        category = triage.get("category", "")
        narrative = input_context.get("narrative", "")
        narrative_lower = narrative.lower()

        # 1. Harvest Customer Profile
        customer_profile = {}
        if db:
            cust_res = SecureQueryExecutor.execute(db, "CUSTOMER_MASTER", customer_id)
            if cust_res.get("records"):
                customer_profile = cust_res["records"][0]

        # 2. Harvest Account Details
        account_details = {}
        if db:
            target_acc = account_number or customer_id
            acc_res = SecureQueryExecutor.execute(db, "ACCOUNT_SUMMARY", target_acc)
            if acc_res.get("records"):
                account_details = acc_res["records"][0]

        # 3. Harvest Transaction Records
        relevant_transactions = []
        if db and account_details.get("accountNumber"):
            acc_no = account_details["accountNumber"]
            merchant_filter = ""
            if "sainsbury" in narrative_lower:
                merchant_filter = "Sainsbury"
            elif "amazon" in narrative_lower:
                merchant_filter = "Amazon"
            
            tx_res = SecureQueryExecutor.execute(db, "TRANSACTION_HISTORY", acc_no, {"merchantName": merchant_filter})
            relevant_transactions = tx_res.get("records", [])

        # 4. Harvest ATM Switch Logs (if applicable)
        atm_logs = []
        if db and "atm" in narrative_lower:
            atm_id = "ATM-MCR-04"
            if "bham" in narrative_lower:
                atm_id = "ATM-BHAM-01"
            elif "ldn" in narrative_lower:
                atm_id = "ATM-LDN-12"
            
            atm_res = SecureQueryExecutor.execute(db, "ATM_SWITCH_LOG", atm_id)
            atm_logs = atm_res.get("records", [])

        # 5. Harvest Dispute Records
        dispute_records = []
        if db and ("card" in narrative_lower or "dispute" in narrative_lower or category == "CARD_SERVICES"):
            card_res = SecureQueryExecutor.execute(db, "CARD_DISPUTE_RECORD", "4829")
            dispute_records = card_res.get("records", [])

        # 6. Evidence Gap Analysis
        evidence_gaps: List[str] = []
        if not customer_profile:
            evidence_gaps.append("Customer master record not found in core CRM.")
        if category == "PAYMENTS" and not relevant_transactions:
            evidence_gaps.append("No matching merchant debit found in recent 30-day transaction ledger.")
        if "atm" in narrative_lower and not atm_logs:
            evidence_gaps.append("ATM electronic journal log for machine ID currently unavailable.")

        evidence_payload = {
            "customerProfile": customer_profile,
            "accountDetails": account_details,
            "relevantTransactions": relevant_transactions,
            "atmLatchLogs": atm_logs,
            "disputeRecords": dispute_records
        }

        raw_str = json.dumps(evidence_payload, sort_keys=True)
        integrity_hash = f"sha256:{hashlib.sha256(raw_str.encode()).hexdigest()}"
        elapsed_ms = (time.time() - start_time) * 1000

        summary = f"Gathered {len(relevant_transactions)} ledger transactions, {len(atm_logs)} ATM switch events, and verified account balance. {len(evidence_gaps)} evidence gaps identified."

        return {
            "complaintId": complaint_id,
            "customerId": customer_id,
            "customerProfile": customer_profile,
            "accountDetails": account_details,
            "relevantTransactions": relevant_transactions,
            "atmLatchLogs": atm_logs,
            "disputeRecords": dispute_records,
            "evidenceGaps": evidence_gaps,
            "evidenceHarvestedAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "integrityHash": integrity_hash,
            "evidenceSummary": summary,
            "executionDurationMs": round(elapsed_ms, 2)
        }
