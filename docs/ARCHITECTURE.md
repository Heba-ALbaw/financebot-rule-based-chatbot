# System Architecture

## Architectural style
FinanceBot uses a small layered architecture:

1. **Presentation:** `app.py` renders the Streamlit chat interface.
2. **Application/service:** `FinanceBot` in `chatbot.py` coordinates intent routing and response handlers.
3. **Domain logic:** `calculations.py` contains pure financial calculation functions.
4. **Intent layer:** `intents.py` normalizes input and maps it to a known intent using regular expressions.
5. **Knowledge layer:** `knowledge_base.py` contains fixed financial education content.
6. **Persistence:** `database.py` owns SQLite initialization and read operations.

## Request lifecycle
1. User enters a message.
2. Streamlit passes the message to `FinanceBot.respond`.
3. `detect_intent` normalizes text and checks patterns in a fixed order.
4. The service selects the corresponding handler.
5. A handler reads sample data or calls a pure calculation function.
6. A response is returned with the detected intent and displayed in the UI.

## Why it is rule-based
There is no model training, embeddings, LLM, remote inference, or probabilistic text generation. Each supported intent has explicit matching patterns and a known handler. This makes behavior deterministic and easier to test, but less flexible than natural-language AI systems.

## Data model
`transactions`:
- `id`: primary key
- `transaction_date`: ISO date string (`YYYY-MM-DD`)
- `description`: transaction label
- `transaction_type`: `income` or `expense`
- `amount`: non-negative numeric amount
- `notes`: optional description

## Security and scope
The included database contains fictional sample data. The app has no login, multi-user separation, bank integration, payment initiation, or transfer capability. Those omissions are deliberate for a safe educational prototype.
