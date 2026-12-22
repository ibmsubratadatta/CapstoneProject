# Process Studio: Customer Notification & Channel API Specification

**Document Reference:** `API-CRB-NOTIF-002`  
**Purpose:** Omnichannel resolution communication dispatch  
**Last Updated:** 2026-12-09  

---

## 1. Dispatch Operations

* `POST /api/v1/notifications/dispatch`
  * Validates delivery template and recipient contact information.
  * Formats compliant PDF or secure mobile push letter.
  * Inserts statutory FOS leaflet attachment where applicable.
  * Emits `CUSTOMER_COMMUNICATION_DISPATCHED` audit event.
