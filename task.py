from datetime import datetime
from typing import List, Dict, Union


class Account:
    """Создание класса Account"""

    def __init__(self, account_holder: str, balance: float = 0):
        """Инициализация"""
        if balance < 0:
            raise ValueError("Отрицательный начальный баланс")

        self.holder = account_holder
        self._balance = balance
        self.operations_history: List[Dict] = []
        if balance > 0:
            self.add_operation('initial_deposit', balance, 'success')

    def add_operation(self, operation_type: str, amount: float, status: str,
                      description: str = "") -> None:
        """Метод добавления операции"""
        operation = {
            'type': operation_type,
            'amount': amount,
            'timestamp': datetime.now(),
            'balance_after': self._balance,
            'status': status,
            'description': description,
        }
        self.operations_history.append(operation)

    def deposit(self, amount: float) -> bool:
        """метод пополнения счета"""
        if amount <= 0:
            self.add_operation('deposit', amount, 'fail',
                               "Сумма должна быть больше нуля")
            return False

        self._balance += amount
        self.add_operation('deposit', amount, 'success')
        return True

    def withdraw(self, amount: float) -> bool:
        """Метод снятия средств"""
        if amount <= 0:
            self.add_operation('withdraw', amount, 'fail',
                               "Сумма должна быть больше нуля")
            return False

        if amount > self._balance:
            self.add_operation('withdraw', amount, 'fail',
                               "Недостаточно средств")
            return False

        self._balance -= amount
        self.add_operation('withdraw', amount, 'success')
        return True

    def get_balance(self) -> float:
        """Метод возврата баланса"""
        return self._balance

    def get_history(self, formatted: bool = False) -> Union[List[Dict], str]:
        """Метод получения истории операций"""
        if not formatted:
            return self.operations_history.copy()

        result = f"История операций для счёта {self.holder}:\n"

        for i, op in enumerate(self.operations_history, 1):
            result += f"{i}. {op['timestamp'].strftime('%Y-%m-%d %H:%M:%S')} "
            result += f"{op['type'].upper():<12} "
            result += f"{op['amount']:>10.2f} "
            result += f"Баланс: {op['balance_after']:>10.2f} "
            result += f"Статус: {op['status']}"
            result += "\n"
        return result

    def __str__(self) -> str:
        return f"Счёт: {self.holder}, Баланс: ${self._balance:.2f}"


if __name__ == "__main__":
    # Создание счёта
    account = Account("Иван Иванович", 1000.0)
    print(account)

    # Пополнение счёта
    account.deposit(500.0)
    print(f"После пополнения: ${account.get_balance():.2f}")

    # Снятие средств
    account.withdraw(200.0)
    print(f"После снятия: ${account.get_balance():.2f}")

    # Неудачные операции
    account.withdraw(2000.0)  # Недостаточно средств
    account.deposit(-100.0)   # Сумма меньше нуля

    # Вывод истории
    print("\n" + account.get_history(formatted=True))
