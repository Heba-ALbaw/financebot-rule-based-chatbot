"""SQLite persistence and repository methods for fictional demonstration data."""
import sqlite3
from pathlib import Path
from datetime import date

DB_PATH = Path(__file__).parent / "data" / "financebot.db"

SAMPLE_TRANSACTIONS = [
    ("2026-12-01", "Salary", "income", 3200.00, "Monthly salary"),
    ("2026-12-02", "Rent", "expense", 950.00, "Apartment rent"),
    ("2026-12-03", "Groceries", "expense", 185.40, "Supermarket"),
    ("2026-12-04", "Transport", "expense", 65.00, "Public transport"),
    ("2026-12-05", "Utilities", "expense", 110.00, "Electricity and water"),
    ("2026-12-06", "Freelance", "income", 350.00, "Fictional side income"),
    ("2026-12-07", "Dining", "expense", 72.50, "Restaurant"),
    ("2026-12-08", "Internet", "expense", 35.00, "Internet bill"),
    ("2026-12-09", "Books", "expense", 28.00, "Books and learning"),
]

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_date TEXT NOT NULL,
                description TEXT NOT NULL,
                transaction_type TEXT NOT NULL CHECK(transaction_type IN ('income','expense')),
                amount REAL NOT NULL CHECK(amount >= 0),
                notes TEXT
            )
        """)
        count = conn.execute("SELECT COUNT(*) FROM transactions").fetchone()[0]
        if count == 0:
            conn.executemany("""
                INSERT INTO transactions
                (transaction_date, description, transaction_type, amount, notes)
                VALUES (?, ?, ?, ?, ?)
            """, SAMPLE_TRANSACTIONS)

class FinanceRepository:
    def get_balance(self):
        with get_connection() as conn:
            income = conn.execute(
                "SELECT COALESCE(SUM(amount),0) FROM transactions WHERE transaction_type='income'"
            ).fetchone()[0]
            expenses = conn.execute(
                "SELECT COALESCE(SUM(amount),0) FROM transactions WHERE transaction_type='expense'"
            ).fetchone()[0]
        return float(income - expenses)

    def get_month_totals(self, year=None, month=None):
        today = date.today()
        year = year or today.year
        month = month or today.month
        prefix = f"{year:04d}-{month:02d}-%"
        with get_connection() as conn:
            rows = conn.execute("""
                SELECT transaction_type, COALESCE(SUM(amount),0) AS total
                FROM transactions WHERE transaction_date LIKE ?
                GROUP BY transaction_type
            """, (prefix,)).fetchall()
        totals = {"income": 0.0, "expenses": 0.0}
        for row in rows:
            key = "income" if row["transaction_type"] == "income" else "expenses"
            totals[key] = float(row["total"])
        return totals

    def get_recent_transactions(self, limit=5):
        with get_connection() as conn:
            rows = conn.execute("""
                SELECT transaction_date AS date, description, transaction_type AS type, amount, notes
                FROM transactions ORDER BY transaction_date DESC, id DESC LIMIT ?
            """, (limit,)).fetchall()
        return [dict(row) for row in rows]

    def get_dashboard_summary(self):
        totals = self.get_month_totals()
        return {
            "balance": self.get_balance(),
            "income": totals["income"],
            "expenses": totals["expenses"],
        }
