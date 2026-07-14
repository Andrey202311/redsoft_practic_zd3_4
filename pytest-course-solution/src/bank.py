class BankAccount:
    """Банковский счет с базовыми операциями."""

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> float:
        """Добавляет сумму к балансу."""
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        """Вычитает сумму из баланса."""
        if amount <= 0:
            raise ValueError("Сумма снятия должна быть положительной")
        if amount > self.balance:
            raise ValueError("Недостаточно средств")
        self.balance -= amount
        return self.balance

    def get_balance(self) -> float:
        return self.balance

    def transfer(self, other: 'BankAccount', amount: float) -> None:
        """Переводит сумму на другой счет."""
        if amount <= 0:
            raise ValueError("Сумма перевода должна быть положительной")
        if amount > self.balance:
            raise ValueError("Недостаточно средств для перевода")
        self.balance -= amount
        other.balance += amount