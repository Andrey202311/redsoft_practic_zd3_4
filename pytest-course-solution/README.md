# pytest-course-solution

Решение практического задания по курсу pytest: банковский модуль с тестами.

## Структура проекта

```
pytest-course-solution/
├── src/                    # Исходный код
│   ├── __init__.py
│   └── bank.py            # Банковский модуль (класс BankAccount)
├── tests/                  # Тесты
│   ├── __init__.py
│   ├── conftest.py        # Фикстуры pytest
│   └── test_bank.py       # 11 тестов для банковского модуля
├── screenshots/           # Скриншоты
├── reports/               # Отчеты тестирования
├── test_manual.py         # Ручной тест
├── run_tests.py          # Скрипт запуска тестов
├── run_all_tests.sh      # Bash скрипт для запуска всех тестов
└── README.md             # Этот файл
```

## Класс BankAccount

Класс реализует функциональность банковского счета:

- `__init__(owner: str, balance: float = 0.0)` - создание счета
- `deposit(amount: float) -> float` - пополнение счета
- `withdraw(amount: float) -> float` - снятие денег
- `get_balance() -> float` - получение текущего баланса
- `transfer(other: BankAccount, amount: float) -> None` - перевод денег на другой счет

## Тесты

В проекте реализованы 11 тестов:

### Основные тесты
1. `test_create_account_with_balance()` - создание счета с балансом
2. `test_create_account_without_balance()` - создание счета без баланса
3. `test_deposit_positive_amount()` - пополнение положительной суммой
4. `test_deposit_negative_amount()` - пополнение отрицательной суммой (ошибка)
5. `test_withdraw_positive_amount()` - снятие денег
6. `test_withdraw_negative_amount()` - снятие отрицательной суммы (ошибка)
7. `test_withdraw_more_than_balance()` - снятие больше баланса (ошибка)
8. `test_transfer_between_accounts()` - перевод между счетами
9. `test_transfer_negative_amount()` - перевод отрицательной суммы (ошибка)
10. `test_transfer_more_than_balance()` - перевод больше баланса (ошибка)
11. `test_example()` - примерный тест для проверки работы pytest

### Фикстуры (conftest.py)
- `empty_account()` - пустой счет
- `account_with_balance()` - счет с балансом 1000
- `two_accounts()` - два счета для тестирования переводов

## Установка и запуск

### 1. Установка зависимостей
```bash
pip install pytest pytest-html pytest-cov
```

### 2. Запуск тестов
```bash
# Базовый запуск
python -m pytest tests/ -v

# С HTML отчетом
python -m pytest tests/ --html=reports/test_report.html --self-contained-html

# С анализом покрытия
python -m pytest tests/ --cov=src --cov-report=html --cov-report=term

# Используя скрипты
python run_tests.py
bash run_all_tests.sh
```

### 3. Ручная проверка
```bash
python test_manual.py
```

## Результаты тестирования

Все 11 тестов проходят успешно:
- Проверка создания счетов
- Проверка операций пополнения и снятия
- Проверка обработки ошибок (отрицательные суммы, недостаточно средств)
- Проверка переводов между счетами

## Автоматизация

Проект включает:
- Автоматические тесты с использованием pytest
- HTML отчеты о тестировании
- Анализ покрытия кода
- Bash скрипты для удобного запуска

## Требования
- Python 3.8+
- pytest 7.0+
- pytest-html (для отчетов)
- pytest-cov (для анализа покрытия)