"""Transaction audit logging and tax reporting."""

import zipfile
from datetime import datetime
from decimal import Decimal
from pathlib import Path

from bank_operator_simulator.security import require_admin

BASE_DIR = Path(__file__).resolve().parent.parent.parent
REPORTS_DIR = BASE_DIR / 'reports'  # reports/ - directory
AUDIT_LOG_FILE = REPORTS_DIR / 'audit.log'  # reports/audit.log
TAX_DIR = REPORTS_DIR / 'to_tax'


def log_transaction(
        operation: str, passport: str, amount: Decimal
) -> None:
    """Append a transaction record to the audit log."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(AUDIT_LOG_FILE, mode='a', encoding='utf-8') as file:
        file.write(f'{timestamp} | {operation} | '
                   f'Паспорт: {passport} | Сумма: {amount} ₽\n')


@require_admin
def create_tax_report(bank) -> tuple[Path, bool]:
    """Generate a tax balance report and archive it to a ZIP file."""
    TAX_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    report_path = TAX_DIR / f'report_{stamp}.txt'
    zip_path = TAX_DIR / f'tax_report_{stamp}.zip'
    total_deposits = sum(
        (client.deposit for client in bank.client_db.values()),
        Decimal(0))
    total_credits = sum(
        (client.credit for client in bank.client_db.values()),
        Decimal(0))
    balance = bank.reserves - total_deposits + 2 * total_credits
    is_valid = (balance == Decimal(5000000))
    with open(report_path, mode='w', encoding='utf-8') as file:
        line = '─' * 45
        file.write(
            f'{line}\n'
            f"| {'Operation date:':<20} | {stamp:<18} |\n"
            f'{line}\n'
            f"| {'Total deposits (₽):':<20} | {total_deposits:<18} |\n"
            f'{line}\n'
            f"| {'Total credits (₽):':<20} | {total_credits:<18} |\n"
            f'{line}\n'
            f"| {'Bank balance (₽):':<20} | {balance:<18} |\n"
            f'{line}\n'
            f"| {'Balance correct:':<20} | {is_valid!s:<18} |\n"
            f'{line}\n')

    with zipfile.ZipFile(zip_path, 'w',
                         compression=zipfile.ZIP_DEFLATED) as z:
        z.write(report_path, arcname=report_path.name)
        if AUDIT_LOG_FILE.exists():
            z.write(AUDIT_LOG_FILE, arcname=AUDIT_LOG_FILE.name)
    return zip_path, is_valid
