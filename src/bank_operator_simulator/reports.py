import zipfile
from decimal import Decimal
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent.parent
REPORTS_DIR = BASE_DIR / 'reports'  # reports/ - directory
AUDIT_LOG_FILE = REPORTS_DIR / 'audit.log'  # reports/audit.log
TAX_DIR = REPORTS_DIR / 'to_tax'


def log_transaction(
        operation: str, passport: str, amount: Decimal
) -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(AUDIT_LOG_FILE, mode='a', encoding='utf-8') as file:
        file.write(f'{timestamp} | {operation} | '
                   f'Паспорт: {passport} | Сумма: {amount} ₽\n')


def create_tax_report(bank) -> tuple[Path, bool]:
    TAX_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    report_path = TAX_DIR / f'report_{stamp}.txt'
    zip_path = TAX_DIR / f'tax_report_{stamp}.zip'
    total_deposits = sum((c.deposit for c in bank.client_db.values()),
                         Decimal('0'))
    total_credits = sum((c.credit for c in bank.client_db.values()),
                        Decimal('0'))
    balance = bank.reserves - total_deposits + 2 * total_credits
    is_valid = (balance == Decimal('5000000'))
    # Запиши текстовый отчёт report_<stamp>.txt в TAX_DIR
    with open(report_path, mode='w', encoding='utf-8') as file:
        file.write(f'{stamp} | {total_deposits} | '
                   f'{total_credits} | {balance} ₽\n'
                   f'{is_valid}')
    # Упакуй его в tax_report_<stamp>.zip с compression=zipfile.ZIP_DEFLATED
    # и arcname=report_path.name (и если AUDIT_LOG_FILE.exists(),
    # докинь в этот же архив и audit.log!).

    with zipfile.ZipFile(zip_path, 'w',
                         compression=zipfile.ZIP_DEFLATED) as z:
        z.write(report_path, arcname=report_path.name)
        if AUDIT_LOG_FILE.exists():
            z.write(AUDIT_LOG_FILE, arcname=AUDIT_LOG_FILE.name)
    # Верни (zip_path, is_valid).
    return zip_path, is_valid

# with open('hi.txt', 'w', encoding='utf-8') as f:
#     f.write('hello zipfile!')
#
# with zipfile.ZipFile('box.zip', 'w', compression=zipfile.ZIP_DEFLATED) as z:
#     z.write('hi.txt')
#
# with zipfile.ZipFile('box.zip', 'r') as z:
#     print(z.namelist())
#     print('---')
#     raw = z.read('hi.txt')
#     text = raw.decode('utf-8')
#     print(text)

# with zipfile.ZipFile('box.zip', 'r') as z:
#     z.extractall('unpacked')
