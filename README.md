# Transaction Reconciliation & Reporting Service

A backend service built using **Python and Django** to ingest transactions from multiple systems, reconcile them, detect inconsistencies, and expose reconciliation results via REST APIs.

This project simulates real-world financial backend behavior such as **multi-system transaction comparison**, **data integrity enforcement**, and **reconciliation reporting**.

---

## 🚀 Features

- Ingest transactions from multiple source systems via REST APIs
- Validate incoming transaction data to ensure correctness
- Store transactions using UUID-based primary keys
- Reconcile transactions across systems to detect:
  - Missing transactions
  - Amount mismatches
  - Status mismatches
- Expose reconciliation results through an API for reporting
- Clean separation of concerns using service-layer architecture
- Admin interface for data inspection and debugging

---

## 🛠️ Tech Stack

- **Language:** Python
- **Framework:** Django, Django REST Framework
- **Database:** PostgreSQL (SQLite for local development)
- **API Testing:** Postman
- **Version Control:** Git & GitHub

---

## 📐 Architecture Overview

- **transactions app**
  - Handles transaction ingestion and validation
  - Exposes REST API for transaction creation

- **reconciliation app**
  - Contains reconciliation logic (service layer)
  - Stores reconciliation results
  - Exposes REST API for reconciliation reporting

- **Service Layer**
  - Business logic separated from API views
  - Makes reconciliation logic reusable and testable

---

## 🔌 API Endpoints

### 1️⃣ Create Transaction

**POST** `/api/transactions/`

```json
{
  "external_id": "TXN1001",
  "source": "SYSTEM_A",
  "amount": 500.00,
  "status": "SUCCESS"
}
