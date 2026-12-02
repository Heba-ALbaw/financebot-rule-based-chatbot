# Business Rules

| ID | Rule |
|---|---|
| BR-01 | Only supported intents are answered with domain-specific responses. |
| BR-02 | Unrecognized questions receive a safe fallback; the bot must not invent an answer. |
| BR-03 | Account balance = sum of all income − sum of all expenses in the demo database. |
| BR-04 | Current-month income includes records whose transaction date is in the current calendar month. |
| BR-05 | Current-month expenses include records whose transaction date is in the current calendar month. |
| BR-06 | Demo budget is a fixed illustrative amount of $1,800 per calendar month. |
| BR-07 | Remaining budget = demo budget − current-month expenses; a negative value means over budget. |
| BR-08 | Savings rate = (current-month income − current-month expenses) ÷ current-month income × 100. |
| BR-09 | If current-month income is zero, savings rate is returned as 0% to avoid division by zero. |
| BR-10 | Loan payment assumes a fixed annual nominal interest rate, monthly installments, and a standard amortizing loan. |
| BR-11 | Loan fees, insurance, taxes, variable rates, and penalties are excluded. |
| BR-12 | Negative income, expenses, budget, spending, or interest rates are rejected by relevant calculation functions. |
| BR-13 | Financial education answers are predefined and informational, not personalized financial advice. |
| BR-14 | The chatbot cannot initiate transactions, transfers, or other financial actions. |

## Assumptions
- All amounts are illustrative USD values.
- Sample transaction records are fictional.
- The monthly budget is a demonstration constant, not a user-configurable budget.
- English keyword/pattern matching is the initial supported language.
