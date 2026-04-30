# 📊 Expense Tracker 2025

> A sleek, modular command-line application built in Python to seamlessly record, manage, and analyze daily expenses. 

Built with a focus on clean backend logic, structured data persistence, and zero-crash initialization, this project serves as a robust tool for personal financial tracking.

---

## ✨ Key Features

* **💸 Rapid Entry:** Quickly log expense amounts, categories, and descriptions.
* **🕒 Auto-Timestamping:** Every transaction is strictly logged with precise system timestamps.
* **💾 Persistent Storage:** Relies on a structured, locally stored JSON database to ensure no data is lost between sessions.
* **📈 Category Analytics:** Instantly aggregates data to display total spending grouped by user-defined categories (e.g., Food, Rent, Academics).
* **🛡️ Bulletproof Initialization:** Automatically verifies and generates necessary data directories and storage files on the first run, preventing runtime crashes.

---

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **Data Storage:** JSON (`data/expenses.json`)
* **Environment:** CLI / Terminal

---

## 📂 Repository Structure
```text
expense-tracker-2025/
├── src/
│   └── tracker.py        # Core application and modular functions
├── data/                 # Auto-generated directory for secure storage
│   └── expenses.json     # Local database (Ignored by Git)
├── .gitignore            # Security rules to prevent local data leaks
└── README.md             # Project documentation