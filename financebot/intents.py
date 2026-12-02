"""Deterministic intent detection. Order matters: specific patterns precede broad keywords."""
import re

INTENTS = {
    "loan_payment": [
        r"\b(calculate|work out|estimate)\b.*\b(loan|mortgage)\b",
        r"\b(loan|mortgage)\b.*\b(monthly payment|payment)\b",
    ],
    "balance": [r"\b(balance|how much money.*account|account.*amount)\b"],
    "transactions": [r"\b(recent|last|show|list).*\b(transactions|purchases|payments)\b",
                     r"\b(transactions|purchases|payments)\b"],
    "expenses": [r"\b(spend|spent|spending|expenses|expenditure)\b"],
    "income": [r"\b(income|earnings|salary received)\b"],
    "budget": [r"\b(budget|left to spend|remaining budget)\b"],
    "savings_rate": [r"\b(savings rate|save percentage|percentage.*save)\b"],
    "compound_interest": [r"\b(compound interest)\b"],
    "emergency_fund": [r"\b(emergency fund)\b"],
    "budgeting_tips": [r"\b(budgeting|budget tips|manage.*money)\b"],
    "help": [r"^\s*(help|what can you do|menu)\s*[?.!]*\s*$"],
}

def normalize_text(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[$,]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

def detect_intent(text: str) -> str:
    normalized = normalize_text(text)
    for intent, patterns in INTENTS.items():
        if any(re.search(pattern, normalized) for pattern in patterns):
            return intent
    return "fallback"
