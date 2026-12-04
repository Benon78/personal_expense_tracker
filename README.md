# Personal Expense Tracker

A modular, command-line personal finance management application built with Python. The project is designed to help users record, organize, monitor, and analyze their income and expenses while demonstrating practical Python programming, data validation, file handling, and data management techniques.

---

## 1. Project Overview

The **Personal Expense Tracker** is a Python-based application developed to simplify personal financial record management.

It allows users to record income and expenses, categorize financial transactions, monitor their financial position, and generate summaries of their spending activities.

The project follows a modular programming approach, separating application logic, transaction management, calculations, validation, reporting, and data persistence into dedicated modules.

The initial version operates using in-memory data storage. Version 2 is being developed to introduce persistent storage using JSON, stronger data integrity controls, data recovery, CSV support, and more advanced financial reporting.

## 2. Project Objectives

The main objectives of this project are to:

- Develop a practical personal finance management tool using Python.
- Apply modular programming principles to build maintainable applications.
- Implement reliable transaction recording and input validation.
- Understand file handling and data persistence using JSON and CSV.
- Apply data integrity and error-handling techniques.
- Develop financial summaries and expense analysis reports.
- Build a foundation for future data analysis applications using Python.

## 3. Core Features

### Implemented Features — Version 1

| Feature | Description |
| --- | --- |
| Transaction Management | Record income and expense transactions. |
| Transaction Identification | Assign unique IDs to transactions. |
| Income Categorization | Organize income using predefined categories. |
| Expense Categorization | Organize expenses using predefined categories. |
| Transaction History | Display recorded financial transactions. |
| Financial Summary | Calculate total income, total expenses, and current balance. |
| Expense Analysis | Calculate spending totals by expense category. |
| Highest Expense Category | Identify the category with the highest expenditure. |
| Input Validation | Validate user inputs before processing transactions. |
| Modular Architecture | Separate application functionality into dedicated Python modules. |

### Planned Features — Version 2

The following features are part of the planned development roadmap.

#### 1. JSON Data Persistence

- Save transactions to a local JSON file.
- Automatically load previously saved transactions when the application starts.
- Create the required data directory and JSON file when necessary.
- Preserve transaction records between application sessions.

#### 2. Data Validation and Integrity

- Validate the structure of stored transaction records.
- Validate transaction data types and business rules.
- Detect missing or invalid fields.
- Identify duplicate transaction IDs.
- Separate valid and invalid transaction records.
- Generate detailed validation error reports.
- Allow users to review and correct invalid records.

#### 3. CSV Data Management

- Export transaction records to CSV files.
- Import transaction records from CSV files.
- Validate imported records before accepting them.
- Support external analysis using spreadsheet applications.

#### 4. Date-Based Transaction Filtering

- Filter transactions by a specified date range.
- Retrieve transactions for a particular month or year.
- Organize financial records chronologically.

#### 5. Advanced Financial Analysis

- Generate monthly income and expense summaries.
- Analyze expenditure by category.
- Identify spending patterns.
- Compare income and expenses across different periods.
- Improve financial reporting and data presentation.

#### 6. Automated Testing

- Introduce automated tests using `pytest`.
- Test transaction creation and validation.
- Test financial calculation functions.
- Test JSON loading and saving.
- Test invalid and corrupted data scenarios.
- Improve application reliability through regression testing.

#### 7. Documentation and Release

- Complete application documentation.
- Document module responsibilities and functions.
- Provide installation and usage instructions.
- Prepare the application for distribution.

## 4. Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3 | Core application development |
| JSON | Structured transaction storage |
| CSV | Transaction import and export |
| pathlib | Cross-platform file and directory management |
| pytest | Automated testing (planned) |
| Git | Version control |
| GitHub | Source code hosting and project management |

The application currently uses Python's built-in libraries. Additional dependencies may be introduced as the project develops.

## 5. Project Architecture

The application uses a modular structure to separate responsibilities and make the codebase easier to maintain and extend.

### Current and Planned Directory Structure

```text
personal_expense_tracker/
│
├── main.py
├── config.py
├── validation.py
├── transactions.py
├── calculations.py
├── reports.py
├── json_handler.py
│
├── data/
│   └── transactions.json
│
├── generated_reports/
│
├── tests/
│
├── README.md
└── .gitignore
```

### Module Responsibilities

| Module | Responsibility |
| --- | --- |
| `main.py` | Application entry point, menu management, and coordination of application operations. |
| `config.py` | Stores application configuration and predefined transaction categories. |
| `validation.py` | Validates user inputs and stored transaction records. |
| `transactions.py` | Handles transaction creation and transaction ID generation. |
| `calculations.py` | Performs financial calculations and transaction analysis. |
| `reports.py` | Displays financial summaries, transaction records, and analysis results. |
| `json_handler.py` | Handles loading and saving transaction data in JSON format. |
| `data/` | Stores persistent application data. |
| `generated_reports/` | Stores exported reports. |
| `tests/` | Contains automated application tests. |

*Note: Some directories and features are planned for future development.*

## 6. Transaction Data Structure

Each transaction is represented as a Python dictionary.

Example:

```python
{
    "id": 1,
    "type": "expense",
    "amount": 15000,
    "category": "food",
    "description": "Lunch",
    "date": "2026-11-10"
}
```

### Transaction Fields

| Field | Data Type | Description |
| --- | --- | --- |
| `id` | Integer | Unique transaction identifier. |
| `type` | String | Transaction type: `income` or `expense`. |
| `amount` | Integer | Transaction amount. |
| `category` | String | Financial transaction category. |
| `description` | String | Short description of the transaction. |
| `date` | String | Transaction date in `YYYY-MM-DD` format. |

Transactions are organized in a list of dictionaries, allowing the application to process multiple financial records efficiently.

## 7. Installation and Setup

### Prerequisites

- Python 3.10 or later recommended.
- Git (optional, for cloning and version control).
- A code editor such as Visual Studio Code.

### Clone the Repository

```bash
git clone <repository-url>
```

Navigate into the project directory:

```bash
cd personal_expense_tracker
```

### Run the Application

```bash
python main.py
```

No external Python packages are required for the current core functionality.

## 8. Application Workflow

The general application workflow is:

1. Start the application.
2. Initialize transaction data.
3. Display the main menu.
4. Select an available operation.
5. Validate user input.
6. Process the requested transaction or report.
7. Display the results.
8. Return to the main menu or exit.

In Version 2, the workflow will also include loading existing records from JSON, validating stored data, handling invalid records, and saving successful changes.

## 9. Data Integrity and Reliability

Data integrity is an important part of the application's development.

The Version 2 implementation is designed to address common data-management problems, including:

- Missing transaction fields.
- Incorrect data types.
- Invalid transaction amounts.
- Unsupported transaction categories.
- Incorrect date formats.
- Duplicate transaction IDs.
- Malformed JSON files.
- Invalid transaction records.

Invalid records will be identified and reported separately from valid records. This approach helps prevent incomplete or unreliable financial data from being used in financial calculations without the user's awareness.

The application is also designed to protect the original stored data during validation and recovery operations.

## 10. Development Roadmap

| Phase | Development Focus | Status |
| --- | --- | --- |
| Phase 1 | Python fundamentals and CLI development | Completed |
| Phase 2 | Transaction management and financial calculations | Completed |
| Phase 3 | Modular application architecture | Completed |
| Phase 4 | JSON persistence | In progress |
| Phase 5 | Data validation and integrity | In progress |
| Phase 6 | Invalid transaction recovery | Planned |
| Phase 7 | CSV import and export | Planned |
| Phase 8 | Date filtering and monthly analysis | Planned |
| Phase 9 | Automated testing with pytest | Planned |
| Phase 10 | Documentation and release | Planned |

## 11. Future Development Opportunities

Beyond Version 2, the project provides a foundation for additional capabilities, including:

- Object-oriented application architecture.
- Database integration using SQLite or PostgreSQL.
- Data visualization using Matplotlib.
- Financial analysis using NumPy and Pandas.
- Interactive dashboards.
- Web-based financial management interfaces.
- More advanced financial performance and trend analysis.

These enhancements will be considered after the core application has achieved reliable data storage, validation, and reporting.

## 12. Learning Outcomes

This project is also a practical software development exercise focused on applying Python to a real-world problem.

It provides experience in:

- Python functions and data structures.
- Modular programming and code organization.
- File handling and structured data storage.
- JSON serialization and deserialization.
- Input validation and exception handling.
- Data integrity and recovery strategies.
- Financial calculations and reporting.
- Version control using Git.
- Automated testing and software maintenance.

The project also establishes a foundation for applying Python to engineering data management and analysis.

## 13. Project Status

**Current release:** Version 1 — Core CLI functionality completed.

**Development version:** Version 2 — JSON persistence, data integrity, recovery, and advanced reporting.

The application is under active development. Features listed under the Version 2 roadmap are planned and should not be considered available until implemented and tested.

## 14. Author

**Developed as a practical Python software development project.**

The project focuses on building reliable, maintainable software while developing practical programming and data-management skills.

---

*Personal Expense Tracker — A practical approach to personal financial data management using Python.*
