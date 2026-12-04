# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned

- GUI installer and local `.desktop` launcher with icon (Stage 5 polish).
- Unit tests for `reports.py` (`log_transaction`, `create_tax_report`).
- Docstring cleanup across `src/bank_operator_simulator/` (`flake8-docstrings`).

## [0.6.3] - 2026-12-04

### Fixed

- Bank class method get_client fixed

## [0.6.1] - 2026-11-30

*Merged via `report_log_fix` (`cdf6697`).*

### Changed

- Formatted the tax report text output (`create_tax_report` in `src/bank_operator_simulator/reports.py`) as an aligned table with descriptive field labels (`Operation date`, `Total deposits (₽)`, `Total credits (₽)`, `Bank balance (₽)`, `Balance correct`).

### Fixed

- Fixed block indentation in `create_tax_report` so the text report file is closed and flushed before writing to the `.zip` archive, and `audit.log` is added while the archive is still open.

## [0.6.0] - 2026-11-30

*Merged via `stage_5_portable`.*

### Added

- **Portable Linux packaging & installer** (Stage 5):
  - `start.sh` — self-locating launcher script running `src/main.py` via the local `.venv` from any working directory.
  - `install.sh` — portable installer deploying the application into a user-chosen target directory, bootstrapping `uv` if missing, and running `uv sync --no-dev`.
  - `build_portable.sh` — build script packaging a clean distribution archive (`dist/bank_operator_simulator-portable.tar.gz`) without dev artifacts or `.git`.

### Changed

- Excluded `dist/` build output in `.gitignore`.

## [0.5.0] - 2026-11-30

*Merged via `TUI_V_01`.*

### Added

- **Interactive TUI** (`src/main.py`):
  - Arrow-key navigation menu via `questionary.select` with grouped `questionary.Choice` items and `questionary.Separator` dividers.
  - Interactive `questionary.text` prompts with non-empty input validation (`not_empty` callback) across all client and transaction inputs.
  - Safe `Ctrl+C` (`None`) cancellation handling in both the main menu and operation prompts.
- Project documentation (`README.md`, `CHANGELOG.md`).

### Changed

- Unified the Python environment on `.venv` managed by `uv` (`pyproject.toml`, `uv.lock`, `requirements.txt`), adding `questionary` as a runtime dependency and `pytest`/`ruff`/`flake8`/`mypy` under dev dependencies.

## [0.4.0] - 2026-11-29

*Merged via `stage_4_tax` (`83c97bb`).*

### Added

- **Reporting module** (`src/bank_operator_simulator/reports.py`):
  - `log_transaction(...)` for appending structured transaction records to `reports/audit.log`.
  - `create_tax_report(bank) -> tuple[Path, bool]` for generating a financial balance report and compressing it into a `.zip` archive under `reports/to_tax/` (`zipfile.ZipFile`, `ZIP_DEFLATED`).
- Tax report generation and submission integrated into the operator menu in `src/main.py`.

### Changed

- Relocated `reports/` to the project root and excluded generated logs/archives via `.gitignore`.
- Refactored project modules for clean integration with audit logging.

## [0.3.0] - 2026-11-29

*Merged via `menu_v_1` (`73a1aa9`) and `menu_visual_update_V_1` (`2cd2ba1`).*

### Added

- **Access control** (`src/bank_operator_simulator/security.py`):
  - `@require_admin` decorator protecting sensitive bank operations (e.g., `Bank.show_reserves`) with administrator password verification and `AdminAuthError` handling.
- **Interactive CLI menu** (`src/main.py`):
  - Full operator workflow (`1`–`8`, `0` to exit) connecting `Operator`, `Bank`, and `Client` operations with exception handling.
- **Testing improvements** (`tests/conftest.py`, `tests/test_bank.py`):
  - Added `monkeypatch` input fixtures to test `@require_admin`-protected methods cleanly under `pytest`.

### Changed

- Updated visual formatting of the client database output in `src/main.py` for better readability.
- Updated project roadmap and backlog in `notes/TZ.md`.

## [0.2.0] - 2026-11-28

*Core banking logic, exception hierarchy, and initial `pytest` suite.*

### Added

- **Custom exception hierarchy** (`src/bank_operator_simulator/exceptions.py`):

  ```text
  BankError(Exception)
  ├── ClientAlreadyExistsError
  ├── ClientNotFoundError
  ├── InvalidAmountError
  ├── InsufficientBankFundsError
  ├── InsufficientClientFundsError
  ├── ClientOverpayWarning
  └── AdminAuthError
  ```

- **Banking operations** on `Bank` (`src/bank_operator_simulator/models.py`):
  - `add_client`, `get_client` — client registration and lookup with duplicate/missing checks.
  - `deposit_money` — client balance top-up synchronized with bank reserves.
  - `issue_loan` — loan issuance with bank reserve overdraft protection.
  - `repay_loan` — loan repayment with overpayment handling (`ClientOverpayWarning`).
- **Unit test suite** (`tests/test_bank.py`, `tests/conftest.py`) configured in `pyproject.toml` covering client registration, deposits, loans, and edge-case exceptions.

## [0.1.0] - 2026-11-23

*Initial MVP setup.*

### Added

- Initial repository structure, technical specification (`notes/TZ.md`), and development log (`notes/tz_development_log.md`).
- Domain models in `src/bank_operator_simulator/models.py`: `Client` (with formatted `__str__` output) and `Bank` base structure.
