import pytest
from src.bank import BankAccount


def test_create_account_with_balance():
    """Проверяет корректную инициализацию счета с начальным балансом."""
    account = BankAccount("Test User", 500.0)
    assert account.owner == "Test User"
    assert account.get_balance() == 500.0


def test_create_account_without_balance():
    """Проверяет, что счет без указания баланса инициализируется с нулем."""
    account = BankAccount("Test User")
    assert account.owner == "Test User"
    assert account.get_balance() == 0.0


def test_deposit_positive_amount(empty_account):
    """Проверяет успешное пополнение счета."""
    empty_account.deposit(100.0)
    assert empty_account.get_balance() == 100.0


def test_deposit_negative_amount(empty_account):
    """Проверяет, что пополнение отрицательной суммой вызывает исключение."""
    with pytest.raises(ValueError, match="Сумма пополнения должна быть положительной"):
        empty_account.deposit(-50.0)


def test_withdraw_positive_amount(account_with_balance):
    """Проверяет успешное снятие средств со счета."""
    account_with_balance.withdraw(300.0)
    assert account_with_balance.get_balance() == 700.0


def test_withdraw_negative_amount(account_with_balance):
    """Проверяет, что снятие отрицательной суммы вызывает исключение."""
    with pytest.raises(ValueError, match="Сумма снятия должна быть положительной"):
        account_with_balance.withdraw(-100.0)


def test_withdraw_more_than_balance(account_with_balance):
    """Проверяет, что снятие суммы больше баланса вызывает исключение."""
    with pytest.raises(ValueError, match="Недостаточно средств"):
        account_with_balance.withdraw(1500.0)


def test_transfer_between_accounts(two_accounts):
    """Проверяет успешный перевод средств между счетами."""
    account1, account2 = two_accounts
    account1.transfer(account2, 500.0)
    
    assert account1.get_balance() == 1500.0
    assert account2.get_balance() == 1500.0


def test_transfer_negative_amount(two_accounts):
    """Проверяет, что перевод отрицательной суммы вызывает исключение."""
    account1, account2 = two_accounts
    with pytest.raises(ValueError, match="Сумма перевода должна быть положительной"):
        account1.transfer(account2, -100.0)


def test_transfer_more_than_balance(two_accounts):
    """Проверяет, что перевод суммы больше баланса вызывает исключение."""
    account1, account2 = two_accounts
    with pytest.raises(ValueError, match="Недостаточно средств для перевода"):
        account1.transfer(account2, 3000.0)


def test_example():
    """Простой тест для проверки работоспособности pytest."""
    assert 2 + 2 == 4