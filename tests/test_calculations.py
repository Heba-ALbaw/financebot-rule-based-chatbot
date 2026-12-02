import pytest
from financebot.calculations import savings_rate, remaining_budget, monthly_loan_payment

def test_savings_rate():
    assert savings_rate(2000, 1500) == pytest.approx(25.0)

def test_savings_rate_zero_income():
    assert savings_rate(0, 100) == 0.0

def test_savings_rate_rejects_negative_values():
    with pytest.raises(ValueError):
        savings_rate(-1, 0)

def test_remaining_budget_can_be_negative():
    assert remaining_budget(100, 125) == -25

def test_loan_payment_zero_interest():
    assert monthly_loan_payment(1200, 0, 1) == pytest.approx(100)

def test_loan_payment_positive_interest():
    assert monthly_loan_payment(12000, 6, 3) == pytest.approx(365.06, abs=0.02)

def test_loan_rejects_invalid_term():
    with pytest.raises(ValueError):
        monthly_loan_payment(1000, 5, 0)
