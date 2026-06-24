from src.models import Expense, Income


def total_income(incomes: list[Income]) -> float:
    return sum(income.amount for income in incomes if income.is_active)


def total_expenses(expenses: list[Expense]) -> float:
    return sum(expense.amount for expense in expenses)


def net_cashflow(income: float, expenses: float) -> float:
    return income - expenses


def runway_months(savings: float, monthly_burn: float) -> float:
    if monthly_burn <= 0:
        return float("inf")

    return savings / monthly_burn