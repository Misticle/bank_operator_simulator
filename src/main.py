from decimal import Decimal, InvalidOperation
from bank_operator_simulator import models
from bank_operator_simulator import exceptions as exc
from bank_operator_simulator.reports import create_tax_report

"""
=== ТЕРМИНАЛ ОПЕРАТОРА БАНКА ===
1. Зарегистрировать клиента
2. Найти клиента по паспорту
3. Показать всех клиентов
4. Пополнить депозит
5. Выдать кредит
6. Погасить кредит
7. [АДМИН] Проверить резервы банка
0. Выход
"""

if __name__ == '__main__':
    # 1. Приветствие
    print(
        'Добро Пожаловать в\nBANK OPERATOR SIMULATOR\ndeveloper: Misticle'
    )

    # 2. Собираем классы банка и константу счетчика клиента
    bank = models.Bank()
    client_number = 0
    deposit = Decimal('0')
    sep_line: str = '\n------------------------\n'

    # 3. Запуск цикла меню
    while True:
        print(
            '\n=== ТЕРМИНАЛ ОПЕРАТОРА БАНКА ===\n'
            '1. Зарегистрировать клиента\n'
            '2. Найти клиента по паспорту\n'
            '3. Показать всех клиентов\n'
            '4. [АДМИН] Пополнить депозит\n'
            '5. [АДМИН] Выдать кредит\n'
            '6. [АДМИН] Погасить кредит\n'
            '7. [АДМИН] Проверить резервы банка\n'
            '8. [АДМИН] Отправить отчёт в налоговую\n'
            '0. Выход\n'
        )

        try:
            choice = input('Выберите пункт меню: ')
        except exc.BankError:
            print('Укажите пункт меню числом от 0 до 7')
        if choice == '1':
            print(f'{sep_line}'
                  f'Зарегистрировать клиента{sep_line}')
            name = input('Введите имя клиента: ')
            passport = input('Введите паспорт: ')
            client_number += 1
            client = models.Client(name=name, passport=passport,
                                   client_number=client_number)
            try:
                bank.add_client(client)
                print('New client added - success')
            except exc.ClientAlreadyExistsError as err:
                print(f'Warning: {err}. try again')

        elif choice == '2':
            print(f'{sep_line}'
                  f'Найти клиента по паспорту{sep_line}')
            find_client = input('input the key passport: ')
            try:
                search_result = bank.get_client(find_client)
                print('Client found - success\n'
                      f'Search result:\n{search_result}'
                      )
            except exc.ClientNotFoundError as err:
                print(f'Warning: {err}. try again')

        elif choice == '3':
            print(f'{sep_line}'
                  f'Показать всех клиентов{sep_line}')
            bank.client_data_base()

        elif choice == '4':
            print(f'{sep_line}'
                  f'Пополнить депозит{sep_line}')
            find_client = input('input the key passport: ')
            try:
                search_result = bank.get_client(find_client)
                print('Client found - success\n'
                      f'Search result:\n{search_result}'
                      )
            except exc.ClientNotFoundError as err:
                print(f'Warning: {err}. try again')
            else:
                try:
                    deposit = Decimal(input('input deposit amount: '))
                    money_deposited = bank.deposit_money(
                        search_result.passport, deposit)
                    print(f'Deposit amount: {deposit}')
                    print(f'Money deposited: {money_deposited}')
                except (exc.InvalidAmountError, InvalidOperation) as err:
                    print(f'Warning: {err}. try again')

        elif choice == '5':
            print(f'{sep_line}'
                  f'Выдать кредит{sep_line}')
            find_client = input('input the key passport: ')
            try:
                search_result = bank.get_client(find_client)
                print('Client found - success\n'
                      f'Search result:\n{search_result}'
                      )
            except exc.ClientNotFoundError as err:
                print(f'Warning: {err}. try again')
            else:
                try:
                    loan = Decimal(input('input loan amount: '))
                    money_deposited = bank.issue_loan(
                        search_result.passport, loan)
                    print(f'loan amount: {loan}')
                    print(f'Credit money: {money_deposited}')
                except (exc.BankError, InvalidOperation) as err:
                    print(f'Warning: {err}. try again')

        elif choice == '6':
            print(f'{sep_line}'
                  f'Погасить кредит{sep_line}')
            find_client = input('input the key passport: ')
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
                    transfer_amount = Decimal(input(
                        'input  pay off transfer amount: '))
                    bank.repay_loan(search_result.passport, transfer_amount)
                    print(f'Client transfered: {transfer_amount} -> ')
                    print('Client`s loan now is: -> '
                          f'{search_result.credit}')
                except (exc.BankError, InvalidOperation) as err:
                    print(f'Warning: {err}. try again')

        elif choice == '7':
            print(f'{sep_line}'
                  f'Проверить резервы банка{sep_line}')
            try:
                print(
                    f'Резервы банка составляют: \n{bank.show_reserves()} ₽.'
                )
            except (exc.BankError, InvalidOperation) as err:
                print(f'Warning: {err}. try again')

        elif choice == '8':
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

        elif choice == '0':
            print(f'{sep_line}'
                  f'Выход{sep_line}'
                  'Shutting down...'
                  )
            break

        else:
            print('Ошибка, повторите ввод')
