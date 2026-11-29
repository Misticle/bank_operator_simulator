"""Main module."""

from decimal import Decimal, InvalidOperation

import questionary

from bank_operator_simulator import exceptions as exc
from bank_operator_simulator import models
from bank_operator_simulator.reports import create_tax_report


def not_empty(text: str) -> bool | str:
    """If empty text were entered as data."""
    if text.strip():
        return True
    return 'You forgot to enter data'


if __name__ == '__main__':
    # 1. Приветствие
    print(
        'Добро Пожаловать в\nBANK OPERATOR SIMULATOR\ndeveloper: Misticle'
    )

    # 2. Собираем классы банка и константу счетчика клиента
    bank = models.Bank()
    client_number = 0
    sep_line: str = '\n------------------------\n'

    # 3. Запуск цикла меню
    while True:

        action = questionary.select(
            "Выберите действие:",
            choices=[
                questionary.Separator('───────────────────────────────────'),
                questionary.Choice("1. Зарегистрировать клиента", value="1"),
                questionary.Choice("2. Найти клиента по паспорту", value="2"),
                questionary.Choice("3. Показать всех клиентов", value="3"),
                questionary.Separator('───────────────────────────────────'),
                questionary.Choice("4. [АДМИН] Пополнить депозит", value="4"),
                questionary.Choice("5. [АДМИН] Выдать кредит", value="5"),
                questionary.Choice("6. [АДМИН] Погасить кредит", value="6"),
                questionary.Choice("7. [АДМИН] Проверить резервы банка",
                                   value="7"),
                questionary.Choice("8. [АДМИН] Отправить отчёт в налоговую",
                                   value="8"),
                questionary.Separator('───────────────────────────────────'),
                questionary.Choice("0. Выход", value="0"),
                questionary.Separator('───────────────────────────────────'),
            ],
        ).ask()

        if action == '1':
            print(f'{sep_line}'
                  f'Зарегистрировать клиента{sep_line}')
            name = questionary.text('Введите имя клиента: ',
                                    validate=not_empty).ask()
            if name is None:
                print('Action declined')
                continue
            passport = questionary.text('Введите паспорт: ',
                                        validate=not_empty).ask()
            if passport is None:
                print('Action declined')
                continue
            client_number += 1
            client = models.Client(name=name, passport=passport,
                                   client_number=client_number)
            try:
                bank.add_client(client)
                print('New client added - success')
            except exc.ClientAlreadyExistsError as err:
                print(f'Warning: {err}. try again')

        elif action == '2':
            print(f'{sep_line}'
                  f'Найти клиента по паспорту{sep_line}')
            find_client = questionary.text('input the key passport: ',
                                           validate=not_empty).ask()
            if find_client is None:
                print('Action declined')
                continue
            try:
                search_result = bank.get_client(find_client)
                print('Client found - success\n'
                      f'Search result:\n{search_result}'
                      )
            except exc.ClientNotFoundError as err:
                print(f'Warning: {err}. try again')

        elif action == '3':
            print(f'{sep_line}'
                  f'Показать всех клиентов{sep_line}')
            bank.client_data_base()

        elif action == '4':
            print(f'{sep_line}'
                  f'Пополнить депозит{sep_line}')
            find_client = questionary.text('input the key passport: ',
                                           validate=not_empty).ask()
            if find_client is None:
                print('Action declined')
                continue
            try:
                search_result = bank.get_client(find_client)
                print('Client found - success\n'
                      f'Search result:\n{search_result}'
                      )
            except exc.ClientNotFoundError as err:
                print(f'Warning: {err}. try again')
            else:
                try:
                    raw_deposit = questionary.text(
                        'input deposit amount: ', validate=not_empty).ask()
                    if raw_deposit is None:
                        print('Action declined')
                        continue
                    deposit = Decimal(raw_deposit)
                    money_deposited = bank.deposit_money(
                        search_result.passport, deposit)
                    print(f'Deposit amount: {deposit}')
                    print(f'Money deposited: {money_deposited}')
                except (exc.InvalidAmountError, InvalidOperation) as err:
                    print(f'Warning: {err}. try again')

        elif action == '5':
            print(f'{sep_line}'
                  f'Выдать кредит{sep_line}')
            find_client = questionary.text('input the key passport: ',
                                           validate=not_empty).ask()
            if find_client is None:
                print('Action declined')
                continue
            try:
                search_result = bank.get_client(find_client)
                print('Client found - success\n'
                      f'Search result:\n{search_result}'
                      )
            except exc.ClientNotFoundError as err:
                print(f'Warning: {err}. try again')
            else:
                try:
                    raw_loan = questionary.text('input loan amount: ',
                                                validate=not_empty).ask()
                    if raw_loan is None:
                        print('Action declined')
                        continue
                    loan = Decimal(raw_loan)
                    money_deposited = bank.issue_loan(
                        search_result.passport, loan)
                    print(f'loan amount: {loan}')
                    print(f'Credit money: {money_deposited}')
                except (exc.BankError, InvalidOperation) as err:
                    print(f'Warning: {err}. try again')

        elif action == '6':
            print(f'{sep_line}'
                  f'Погасить кредит{sep_line}')
            find_client = questionary.text('input the key passport: ',
                                           validate=not_empty).ask()
            if find_client is None:
                print('Action declined')
                continue
            try:
                search_result = bank.get_client(find_client)
                print('Client found - success\n'
                      f'Search result:\n{search_result}'
                      )
            except exc.ClientNotFoundError as err:
                print(f'Warning: {err}. try again')
            else:
                try:
                    print(f'loan amount: {search_result.credit}')
                    raw_transfer_amount = questionary.text(
                        'input  pay off transfer amount: ',
                        validate=not_empty).ask()
                    if raw_transfer_amount is None:
                        print('Action declined')
                        continue
                    transfer_amount = Decimal(raw_transfer_amount)
                    bank.repay_loan(search_result.passport, transfer_amount)
                    print(f'Client transfered: {transfer_amount} -> ')
                    print('Client`s loan now is: -> '
                          f'{search_result.credit}')
                except (exc.BankError, InvalidOperation) as err:
                    print(f'Warning: {err}. try again')

        elif action == '7':
            print(f'{sep_line}'
                  f'Проверить резервы банка{sep_line}')
            try:
                print(
                    f'Резервы банка составляют: \n{bank.show_reserves()} ₽.'
                )
            except (exc.BankError, InvalidOperation) as err:
                print(f'Warning: {err}. try again')

        elif action == '8':
            try:
                zip_path, is_valid = create_tax_report(bank)
                print(f'Report has been created in {zip_path}')
                print(f'Zip name: {zip_path.name}')
                if is_valid:
                    print('Налоговая: проверка пройдена, баланс сходится!')
                else:
                    print(
                        'Налоговая: ВНИМАНИЕ! Обнаружено расхождение баланса!')
            except (exc.BankError) as err:
                print(f'Warning: {err}. try again')

        elif action is None or action == "0":
            print(f'{sep_line}'
                  f'Выход{sep_line}'
                  'Shutting down...'
                  )
            break
