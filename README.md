# Bank Operator Simulator

A console-based (CLI) application simulating a bank operator workstation. Built as a pet project during the Yandex Practicum *Python Developer* course to practice object-oriented programming, custom exception hierarchies, access-control decorators, file handling, ZIP archiving, and unit testing with `pytest`.

## Features

- **Client Management:** Register new clients with personal details, passport data, and an initial balance; look up clients and view formatted client records.
- **Financial Operations:**
  - Deposit funds to a client's account (increases bank reserves).
  - Issue loans with bank reserve overdraft protection.
  - Repay loans (reduces client debt and restores bank reserves).
- **Role-Based Access Control:** Sensitive operations (such as viewing total bank reserves) are protected by the `@require_admin` decorator requiring an administrator password.
- **Audit Logging & Tax Reporting:**
  - Transaction audit trail written to `reports/audit.log`.
  - Financial balance report generation packaged into `.zip` archives under `reports/to_tax/` using `zipfile` (`ZIP_DEFLATED`).

## Tech Stack & Requirements

- **Python:** `>= 3.11`
- **Testing:** `pytest`
- **Linting / Type Checking:** `ruff`, `flake8`, `mypy` (dev environment)

## Installation & Usage

1. Clone the repository and navigate to the project directory:

   ```bash
   cd bank_operator_simulator
   ```

2. Create and activate a virtual environment, then install dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

   *(If using `uv`, run `uv sync`.)*

3. Run the application:

   ```bash
   PYTHONPATH=src python src/main.py
   ```

4. Run the test suite:

   ```bash
   pytest
   ```

## Project Structure

```text
bank_operator_simulator/
├── notes/                              # Specifications and design logs
│   ├── TZ.md                           # Technical specification
│   ├── tz_development_log.md           # Requirements & architecture evolution log
│   └── ai_log.md                       # Mentor tracking log
├── reports/                            # Generated logs and tax archives
│   ├── audit.log                       # Transaction audit log
│   └── to_tax/                         # Compressed (.zip) tax reports
├── src/
│   ├── main.py                         # Interactive console menu (CLI)
│   └── bank_operator_simulator/
│       ├── __init__.py
│       ├── models.py                   # Client and Bank domain models
│       ├── exceptions.py               # Custom exception hierarchy
│       ├── security.py                 # @require_admin access-control decorator
│       └── reports.py                  # Audit logging and ZIP tax report generation
├── tests/
│   ├── conftest.py                     # Pytest fixtures and monkeypatch helpers
│   └── test_bank.py                    # Unit tests for banking operations
├── CHANGELOG.md
├── build_portable.sh                   # Build portable .tar.gz archive
├── install.sh                          # Install into target directory via uv
├── pyproject.toml
├── README.md
├── requirements.txt
└── start.sh                            # Portable launcher script
```

## Portable Linux Build (Stage 5)

To build a clean portable archive (`dist/bank_operator_simulator-portable.tar.gz`):

```bash
./build_portable.sh
```

To install into any directory (e.g. `~/apps/bank_operator_simulator`) and run from anywhere:

```bash
./install.sh ~/apps/bank_operator_simulator
~/apps/bank_operator_simulator/start.sh
```

## Roadmap

- **Stage 1:** Core models (`Client`, `Bank`) and basic CLI — *Done*
- **Stage 2:** Custom exceptions, loan/deposit business rules, and `pytest` unit tests — *Done*
- **Stage 3:** `@require_admin` security decorator and full CLI menu — *Done*
- **Stage 4:** Audit logging and `.zip` tax report archiving — *Done*
- **Stage 5:** Interactive arrow-key TUI (`questionary`) and portable Linux build — *Done*
