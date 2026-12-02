"""Pure, testable financial calculation functions."""

def savings_rate(income: float, expenses: float) -> float:
    """Return savings rate as a percentage of income."""
    if income < 0 or expenses < 0:
        raise ValueError("Income and expenses cannot be negative.")
    if income == 0:
        return 0.0
    return ((income - expenses) / income) * 100


def remaining_budget(budget: float, spent: float) -> float:
    if budget < 0 or spent < 0:
        raise ValueError("Budget and spending cannot be negative.")
    return budget - spent


def monthly_loan_payment(principal: float, annual_rate_percent: float, years: int) -> float:
    """Calculate fixed monthly payment for a standard amortizing loan."""
    if principal <= 0:
        raise ValueError("Loan principal must be greater than zero.")
    if annual_rate_percent < 0:
        raise ValueError("Interest rate cannot be negative.")
    if years <= 0:
        raise ValueError("Loan term must be greater than zero.")
    months = years * 12
    monthly_rate = annual_rate_percent / 100 / 12
    if monthly_rate == 0:
        return principal / months
    return principal * monthly_rate / (1 - (1 + monthly_rate) ** (-months))
