from financebot.intents import detect_intent

def test_balance_intent():
    assert detect_intent("What is my account balance?") == "balance"

def test_expense_intent():
    assert detect_intent("How much did I spend this month?") == "expenses"

def test_compound_interest_intent():
    assert detect_intent("Explain compound interest") == "compound_interest"

def test_unknown_question_falls_back():
    assert detect_intent("Can you book me a flight?") == "fallback"

def test_help_intent():
    assert detect_intent("help") == "help"
