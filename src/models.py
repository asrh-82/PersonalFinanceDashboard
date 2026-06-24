from dataclasses import dataclass


@dataclass
class Income:
    name: str
    amount: float
    frequency: str
    is_active: bool = True


@dataclass
class Expense:
    name: str
    category: str
    amount: float
    is_fixed: bool = False


@dataclass
class BudgetMonth:
    month: str
    expected_income: float
    actual_income: float
    expected_expenses: float
    actual_expenses: float
    starting_savings: float
    ending_savings: float


@dataclass
class Scenario:
    name: str
    months_until_new_job: int
    monthly_income: float
    monthly_expenses: float
    starting_savings: float