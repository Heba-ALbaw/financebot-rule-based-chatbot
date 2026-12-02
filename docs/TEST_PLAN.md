# Test Plan

## Objectives
Verify deterministic intent routing, financial calculation correctness, safe handling of invalid inputs, and the fallback behavior.

## Test coverage

| Test ID | Area | Scenario | Expected result |
|---|---|---|---|
| TC-01 | Intent | Ask for account balance | `balance` intent |
| TC-02 | Intent | Ask how much was spent | `expenses` intent |
| TC-03 | Intent | Ask about compound interest | `compound_interest` intent |
| TC-04 | Intent | Ask an unsupported question | `fallback` intent |
| TC-05 | Calculation | Income 2,000 and expenses 1,500 | Savings rate 25% |
| TC-06 | Calculation | Zero income | Savings rate 0%, no division error |
| TC-07 | Calculation | Budget 100, spent 125 | Remaining budget -25 |
| TC-08 | Loan | Principal 1,200, 0%, 1 year | Monthly payment 100 |
| TC-09 | Loan | Principal 12,000, 6%, 3 years | Monthly payment about 365.06 |
| TC-10 | Validation | Negative principal or zero years | ValueError |
| TC-11 | Chatbot | Empty message | Prompt user to enter a question |
| TC-12 | Chatbot | Loan question missing parameters | Show required input format |

## Execute
Run `pytest -q` from the project root.

## Manual UI checks
1. Start with `streamlit run app.py`.
2. Submit each example question in the README.
3. Confirm that unknown questions receive the fallback response.
4. Confirm that the sample-data expander displays records.
5. Clear the conversation and confirm the chat history resets.

## Known gaps
The automated suite focuses on core logic. A production release should add repository/database integration tests, UI tests, security testing, date-boundary tests, and broader natural-language variations.
