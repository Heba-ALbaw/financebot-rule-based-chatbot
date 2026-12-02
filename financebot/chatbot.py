"""Chatbot orchestration and rule handlers."""
import re
from datetime import date

from .calculations import savings_rate, remaining_budget, monthly_loan_payment
from .intents import detect_intent
from .knowledge_base import KNOWLEDGE

# Fictional monthly budget categories used for the demo.
DEMO_BUDGET = 1800.00

class FinanceBot:
    def __init__(self, repository):
        self.repository = repository

    def respond(self, message: str) -> dict:
        if not isinstance(message, str) or not message.strip():
            return {"intent": "fallback", "response": "Please enter a question so I can help."}

        intent = detect_intent(message)
        handlers = {
            "balance": self._balance,
            "transactions": self._transactions,
            "expenses": self._expenses,
            "income": self._income,
            "budget": self._budget,
            "savings_rate": self._savings,
            "loan_payment": lambda: self._loan(message),
            "compound_interest": lambda: KNOWLEDGE["compound_interest"],
            "emergency_fund": lambda: KNOWLEDGE["emergency_fund"],
            "budgeting_tips": lambda: KNOWLEDGE["budgeting_tips"],
            "help": self._help,
        }
        response = handlers.get(intent, self._fallback)()
        return {"intent": intent, "response": response}

    def _balance(self):
        balance = self.repository.get_balance()
        return f"Your demo account balance is **${balance:,.2f}**. This figure is calculated from all sample income and expense records."

    def _transactions(self):
        rows = self.repository.get_recent_transactions(5)
        if not rows:
            return "There are no transactions in the demo database."
        lines = ["Here are your five most recent demo transactions:"]
        for row in rows:
            sign = "+" if row["type"] == "income" else "-"
            lines.append(f"- {row['date']} — {row['description']}: {sign}${row['amount']:,.2f}")
        return "\n".join(lines)

    def _expenses(self):
        totals = self.repository.get_month_totals()
        return f"Your recorded expenses for the current calendar month are **${totals['expenses']:,.2f}**."

    def _income(self):
        totals = self.repository.get_month_totals()
        return f"Your recorded income for the current calendar month is **${totals['income']:,.2f}**."

    def _budget(self):
        totals = self.repository.get_month_totals()
        left = remaining_budget(DEMO_BUDGET, totals["expenses"])
        status = "within" if left >= 0 else "over"
        return (
            f"Your fictional monthly demo budget is **${DEMO_BUDGET:,.2f}**. "
            f"You have spent **${totals['expenses']:,.2f}**, so you are "
            f"**${abs(left):,.2f} {('under' if left >= 0 else 'over')}** the budget "
            f"and are {status} the limit."
        )

    def _savings(self):
        totals = self.repository.get_month_totals()
        rate = savings_rate(totals["income"], totals["expenses"])
        saved = totals["income"] - totals["expenses"]
        return (
            f"Your current-month demo savings are **${saved:,.2f}**, giving a savings rate "
            f"of **{rate:.1f}%**. Formula: (income − expenses) ÷ income × 100. "
            "This is a simple cash-flow measure, not a full financial assessment."
        )

    def _loan(self, message):
        # Supported format: "... for 12000 at 6% over 3 years"
        pattern = r"\bfor\s+(\d+(?:\.\d+)?)\s+at\s+(\d+(?:\.\d+)?)\s*%\s+over\s+(\d+)\s+years?\b"
        match = re.search(pattern, message.lower().replace(",", ""))
        if not match:
            return (
                "I can estimate a fixed-rate loan payment. Please use this format: "
                "`calculate loan payment for 12000 at 6% over 3 years`."
            )
        principal, rate, years = float(match.group(1)), float(match.group(2)), int(match.group(3))
        try:
            payment = monthly_loan_payment(principal, rate, years)
        except ValueError as exc:
            return f"I can't calculate that loan: {exc}"
        total = payment * years * 12
        interest = total - principal
        return (
            f"For a **${principal:,.2f}** loan at **{rate:.2f}%** annual interest over **{years} years**, "
            f"the estimated monthly payment is **${payment:,.2f}**. Estimated total paid: "
            f"**${total:,.2f}**; estimated interest: **${interest:,.2f}**. "
            "Assumes a fixed annual rate, monthly payments, and no fees or taxes."
        )

    def _help(self):
        return (
            "I can help with these supported topics:\n"
            "- Account balance and recent transactions\n"
            "- Current-month income and expenses\n"
            "- Demo budget remaining and savings rate\n"
            "- Fixed-rate loan payment estimates\n"
            "- Compound interest, emergency funds, and budgeting basics\n\n"
            "Try asking: `How much did I spend this month?`"
        )

    def _fallback(self):
        return (
            "I'm not sure how to answer that yet. I support account balance, transactions, "
            "income, expenses, budget, savings rate, basic loan-payment estimates, and selected "
            "financial education topics. Type **help** to see examples. I won't guess about unsupported topics."
        )
