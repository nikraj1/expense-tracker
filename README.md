\# Expense Tracker 2025 💰



A modular, command-line expense tracking application built in Python. This tool allows users to quickly record daily expenses, view a history of their spending, and generate category-wise financial summaries. 



This project demonstrates core backend logic, file handling, and structured data storage using JSON.



\## Features

\* \*\*Record Expenses:\*\* Quickly input amounts, categories, and descriptions.

\* \*\*Auto-Timestamping:\*\* Each entry is automatically tagged with the current date and time.

\* \*\*Data Persistence:\*\* Expenses are safely stored and retrieved from a structured JSON file.

\* \*\*Category Summaries:\*\* Automatically calculates and displays total spending grouped by category (e.g., Food, Travel, Rent).

\* \*\*Safe Initialization:\*\* Automatically generates necessary directories and data files on first run to prevent crashes.



\## Tech Stack

\* \*\*Language:\*\* Python 3.x

\* \*\*Storage:\*\* JSON (`data/expenses.json`)



\## Folder Structure

```text

expense-tracker-2025/

├── src/

│   └── tracker.py        # Core application logic

├── data/                 # Auto-generated directory for storage

│   └── expenses.json     # Local database (ignored by Git)

├── .gitignore            # Security rules for Git

└── README.md             # Project documentation

