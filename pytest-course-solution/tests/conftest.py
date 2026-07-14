import pytest
from src.bank import BankAccount


@pytest.fixture
def empty_account():
    """Пустой счет для тестирования операций пополнения."""
    return BankAccount("Test User", 0.0)


@pytest.fixture
def account_with_balance():
    """Счет с балансом 1000 для тестирования снятия средств."""
    return BankAccount("Test User", 1000.0)


@pytest.fixture
def two_accounts():
    """Два связанных счета для тестирования переводов."""
    account1 = BankAccount("Alice", 2000.0)
    account2 = BankAccount("Bob", 1000.0)
    return account1, account2