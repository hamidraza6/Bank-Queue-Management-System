# Bank-Queue-Management-System
# 🏦 Bank Queue Management System

A Python-based desktop application for managing customer queues at a bank branch. Customers are issued numbered tokens upon arrival, served in strict first-come, first-served order (FIFO), and all activity is automatically logged with timestamps for record-keeping and audit purposes.

---

## 📖 Description

The **Bank Queue Management System** is a lightweight, offline desktop tool designed to streamline customer service at bank counters. Instead of manual paper-based token systems, this app digitizes the entire process — from issuing tokens to tracking service history.

When a customer arrives, a staff member enters their name into the system and they are assigned the next available token number. The queue is managed automatically, ensuring fairness and order. Once a customer is served, their details (token number, name, and timestamp) are saved permanently to a JSON file, providing a reliable service history. Every queue action — additions and services — is also written to a plain-text log file, making it easy to review daily activity.

This system is ideal for small to medium bank branches looking for a simple, no-internet-required solution to reduce wait-time confusion and maintain organized customer flow.

---

## 📋 Features

- Add customers to a waiting queue with token assignment
- Serve customers in first-come, first-served order
- Persistent customer records saved as JSON
- Activity logging with timestamps to a `.txt` file
- Simple UI built with Python (Tkinter)

---

## 📁 Project Structure

```
bank-queue-system/
├── Banking_UI.py            # Main application (UI + queue logic)
├── BanK_customer_record.json  # Saved records of served customers
├── bank_records.txt         # Log file of all queue activity
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x

### Run the App

```bash
python Banking_UI.py
```

No external libraries required — uses Python's built-in `tkinter`, `json`, and `logging` modules.

---

## 📄 Data Files

### `BanK_customer_record.json`
Stores details of each served customer:

```json
[
  {
    "token": 1,
    "name": "Hammad",
    "served_at": "2025-11-03T17:01:28"
  }
]
```

### `bank_records.txt`
A human-readable activity log:

```
2026-05-23 10:57:44 - Served: Raza
2026-05-23 10:57:48 - Served: Ali
```

---

## 🖥️ How It Works

1. Enter a customer name and click **Add to Queue** — they receive a token number.
2. Click **Serve Next** — the customer at the front of the queue is served.
3. Their record is saved to `BanK_customer_record.json` and the event is logged to `bank_records.txt`.

---

## 📌 Sample Session

| Token | Name   | Served At           |
|-------|--------|---------------------|
| 1     | Raza   | 2026-05-23 10:57:44 |
| 2     | Ali    | 2026-05-23 10:57:48 |
| 3     | Hamid  | 2026-05-23 10:57:51 |
| 4     | Hammad | 2026-05-23 10:57:57 |
| 5     | Hameed | 2026-05-23 10:58:00 |
| 6     | Zohaib | 2026-05-23 10:58:03 |

---
