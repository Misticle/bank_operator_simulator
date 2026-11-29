from decimal import Decimal
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent.parent
REPORTS_DIR = BASE_DIR / 'reports'  # reports/ - directory
AUDIT_LOG_FILE = REPORTS_DIR / 'audit.log'  # reports/audit.log


def log_transaction(
        operation: str, passport: str, amount: Decimal
) -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(AUDIT_LOG_FILE, mode='a', encoding='utf-8') as file:
        file.write(f'{timestamp} | {operation} | '
                   f'Паспорт: {passport} | Сумма: {amount} ₽\n')
