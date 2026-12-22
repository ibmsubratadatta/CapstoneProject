# Process Studio: Core Banking API Integration Specification

**Document Reference:** `API-CRB-CORE-001`  
**Interface:** Mock Banking Core REST / MCP Adapters  
**Security:** TLS 1.3, Mutual TLS (mTLS), Token Scoping  
**Last Updated:** 2026-12-09  

---

## 1. Endpoints & Mock Adapter Contracts

### Endpoint 1: Customer Profile API
* `GET /mock-core/customers/{customerId}`
* Returns customer demographics, segment, account list, risk rating, declared vulnerability flags.

### Endpoint 2: Accounts & Balances API
* `GET /mock-core/accounts/{accountNumber}`
* Returns account status, sort code, current ledger balance, available balance, overdraft limits.

### Endpoint 3: Transaction Ledger Search API
* `POST /mock-core/transactions/search`
* Query parameters: `accountNumber`, `fromDate`, `toDate`, `minAmount`, `maxAmount`, `merchantName`.
* Returns transaction records, authorization codes, terminal IDs, duplicate debit indicators.

### Endpoint 4: ATM Electronic Journal & Switch API
* `GET /mock-core/atm-switch/logs/{atmId}`
* Returns physical cash cassette balance, sensor logs, dispense errors, hardware timeout logs.

### Endpoint 5: Card Scheme Dispute Gateway
* `GET /mock-core/card-disputes/{cardLast4}`
* Returns chargeback lifecycle status, scheme network reference, provisional credit records.
