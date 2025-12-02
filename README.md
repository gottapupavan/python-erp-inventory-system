# Mini-ERP Inventory Manager

A Python-based backend logic script that simulates the core inventory management features of an ERP system.

## 🧠 Architectural Choices & Logic
* **Separation of Concerns:** I created a `Product` class for data encapsulation and an `InventoryManager` class for business logic. This mimics the Model-Controller architecture used in frameworks like Frappe.
* **Scalability:** I utilized a Python Dictionary (`Hash Map`) for storing products. This ensures **O(1)** (constant time) lookup speed, meaning the system remains fast whether it has 10 items or 1 million items.
* **Data Integrity:** The `update_stock` method includes validation logic to prevent negative inventory, ensuring the system state remains valid.

## 🛡️ Security & Type Safety
* **Type Hinting:** All functions use Python 3 type hints (`: str`, `: int`) to reduce bugs and make the code self-documenting.
* **Error Handling:** Custom `ValueError` exceptions are raised for invalid transactions rather than letting the program crash silently.

## 🚀 How to Run
```bash
python main.py
