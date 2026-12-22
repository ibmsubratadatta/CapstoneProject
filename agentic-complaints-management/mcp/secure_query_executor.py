import hashlib
import json
import time
from typing import Dict, Any, List
from sqlalchemy.orm import Session
from backend.app.models.banking_data import (
    MockCustomerModel,
    MockAccountModel,
    MockTransactionModel,
    MockAtmLogModel,
    MockCardDisputeModel
)

class SecureQueryExecutor:
    """MCP Tool: secure-query-executor
    Provides safe, parameterized, read-only queries against Clearview Retail Bank core records.
    """

    @staticmethod
    def execute(db: Session, query_type: str, target_identifier: str, filters: Dict[str, Any] = None) -> Dict[str, Any]:
        start_time = time.time()
        filters = filters or {}
        records: List[Dict[str, Any]] = []

        if query_type == "CUSTOMER_MASTER":
            cust = db.query(MockCustomerModel).filter(
                (MockCustomerModel.customer_id == target_identifier) | 
                (MockCustomerModel.email == target_identifier)
            ).first()
            if cust:
                records.append({
                    "customerId": cust.customer_id,
                    "fullName": cust.full_name,
                    "email": cust.email,
                    "phone": cust.phone,
                    "postcode": cust.postcode,
                    "segment": cust.segment,
                    "tenureYears": cust.tenure_years,
                    "isVulnerable": cust.is_vulnerable,
                    "vulnerabilityNotes": cust.vulnerability_notes
                })

        elif query_type == "ACCOUNT_SUMMARY":
            accounts = db.query(MockAccountModel).filter(
                (MockAccountModel.customer_id == target_identifier) | 
                (MockAccountModel.account_number == target_identifier)
            ).all()
            for acc in accounts:
                records.append({
                    "accountNumber": acc.account_number,
                    "customerId": acc.customer_id,
                    "sortCode": acc.sort_code,
                    "accountType": acc.account_type,
                    "currentBalance": acc.current_balance,
                    "availableBalance": acc.available_balance,
                    "overdraftLimit": acc.overdraft_limit,
                    "status": acc.status
                })

        elif query_type == "TRANSACTION_HISTORY":
            query = db.query(MockTransactionModel).filter(
                MockTransactionModel.account_number == target_identifier
            )
            if "merchantName" in filters and filters["merchantName"]:
                query = query.filter(MockTransactionModel.merchant_name.ilike(f"%{filters['merchantName']}%"))
            txs = query.order_by(MockTransactionModel.timestamp.desc()).limit(20).all()
            for tx in txs:
                records.append({
                    "transactionId": tx.transaction_id,
                    "accountNumber": tx.account_number,
                    "timestamp": tx.timestamp.isoformat() if tx.timestamp else None,
                    "amount": tx.amount,
                    "merchantName": tx.merchant_name,
                    "mcc": tx.mcc,
                    "terminalId": tx.terminal_id,
                    "authArn": tx.auth_arn,
                    "transactionType": tx.transaction_type,
                    "isDisputed": tx.is_disputed
                })

        elif query_type == "ATM_SWITCH_LOG":
            logs = db.query(MockAtmLogModel).filter(
                MockAtmLogModel.atm_id == target_identifier
            ).all()
            for l in logs:
                records.append({
                    "atmId": l.atm_id,
                    "timestamp": l.timestamp.isoformat() if l.timestamp else None,
                    "eventType": l.event_type,
                    "cassetteSurplusGbp": l.cassette_surplus_gbp,
                    "errorCode": l.error_code,
                    "status": l.status
                })

        elif query_type == "CARD_DISPUTE_RECORD":
            disputes = db.query(MockCardDisputeModel).filter(
                MockCardDisputeModel.card_last4 == target_identifier
            ).all()
            for d in disputes:
                records.append({
                    "disputeId": d.dispute_id,
                    "cardLast4": d.card_last4,
                    "claimReason": d.claim_reason,
                    "schemeNetwork": d.scheme_network,
                    "chargebackStatus": d.chargeback_status,
                    "disputeAmount": d.dispute_amount
                })

        elapsed_ms = (time.time() - start_time) * 1000
        raw_dump = json.dumps(records, sort_keys=True)
        integrity_hash = f"sha256:{hashlib.sha256(raw_dump.encode()).hexdigest()}"

        return {
            "status": "SUCCESS" if records else "NO_RECORDS_FOUND",
            "queryType": query_type,
            "targetIdentifier": target_identifier,
            "recordCount": len(records),
            "records": records,
            "executionTimeMs": round(elapsed_ms, 2),
            "dataIntegrityHash": integrity_hash
        }
