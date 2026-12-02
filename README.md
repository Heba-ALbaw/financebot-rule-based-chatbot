# FinanceBot — Rule-Based Personal Finance Assistant

FinanceBot is a portfolio-ready, **rule-based** personal-finance chatbot built with Python and Streamlit.
It recognizes supported intents using deterministic rules and keyword patterns, retrieves synthetic account data
from SQLite, performs transparent financial calculations, and responds with predefined educational content.

> This is an educational demo. It is not connected to a bank, does not move money, and does not provide
> personalized investment, tax, legal, or credit advice. All sample financial records are fictional.

## Features

- Account balance and recent transaction lookup
- Monthly income, expense, and net-cash-flow summaries
- Budget status and remaining-budget calculations
- Savings-rate calculation
- Loan monthly-payment estimation (fixed-rate amortizing loan)
- Financial education answers: budgeting, emergency funds, compound interest, APR
- Deterministic intent matching, clarification and fallback handling
- SQLite database initialized with synthetic demo records
- Streamlit chat UI with quick prompts and a data overview
- Unit tests for core financial calculations and intent detection

## Architecture

```text
Streamlit UI
    |
Chatbot service
    |
Input normalization -> Intent router -> Rule handlers
                                   |         |
                                   |         +--> Financial calculations
                                   +------------> Knowledge base / SQLite repository
    |
Response (text + optional structured data)
```

## Requirements

- Python 3.10+
- pip

## Run locally

```bash
# 1. Create and activate a virtual environment
python -m venv .venv

# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the application
streamlit run app.py
```

The database is created automatically at `financebot/data/financebot.db` with fictional data on first run.
To reset the demo database, stop the app and delete that `.db` file; it will be recreated on next launch.

## Example questions

- `What is my account balance?`
- `Show my recent transactions`
- `How much did I spend this month?`
- `How much income did I receive this month?`
- `How much budget do I have left?`
- `What is my savings rate?`
- `Calculate a loan payment for 12000 at 6% over 3 years`
- `What is compound interest?`
- `How do I build an emergency fund?`

For a loan question, the supported format is:
`calculate loan payment for AMOUNT at RATE% over YEARS years`
For example: `calculate loan payment for 12000 at 6% over 3 years`.

## Run tests

```bash
pytest -q
```

## Project structure

```text
financebot-rule-based/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── financebot/
│   ├── __init__.py
│   ├── chatbot.py
│   ├── calculations.py
│   ├── database.py
│   ├── intents.py
│   ├── knowledge_base.py
│   └── data/
├── tests/
│   ├── test_calculations.py
│   └── test_intents.py
└── docs/
    ├── ARCHITECTURE.md
    ├── BUSINESS_RULES.md
    ├── TEST_PLAN.md
    └── USER_GUIDE.md
```

## Design notes

1. **Rule-based, not generative AI:** FinanceBot uses regular expressions, keywords, explicit handlers, and a fixed knowledge base. It does not call an LLM or external AI API.
2. **Explainable calculations:** Each calculation is implemented in a dedicated function and tested independently.
3. **Separation of concerns:** UI, routing, data access, calculations, and content are separate modules.
4. **Safe demo data:** The app only reads local synthetic records. It has no payment or transfer capability.
5. **Known limitations:** Intent matching is English-only and intentionally narrow. Ambiguous queries receive a clarification or fallback response rather than an invented answer.

## Future improvements

- Add authentication and per-user data isolation before supporting multiple users.
- Add configurable budgets and transaction import with validation.
- Add more intents and a confidence/ambiguity policy.
- Add audit logging, input validation, database migrations, and integration tests.
- Add localization and accessibility improvements.
