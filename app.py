import streamlit as st
import pandas as pd

from financebot.chatbot import FinanceBot
from financebot.database import FinanceRepository, initialize_database

st.set_page_config(
    page_title="FinanceBot | Personal Finance Assistant",
    page_icon="💼",
    layout="wide",
)

@st.cache_resource
def get_bot():
    initialize_database()
    return FinanceBot(FinanceRepository())

bot = get_bot()

st.title("💼 FinanceBot")
st.caption("A transparent, rule-based personal finance assistant")
st.info(
    "Educational demo using fictional sample data. Not connected to a bank and not a substitute "
    "for professional financial advice."
)

with st.sidebar:
    st.header("Try a question")
    prompts = [
        "What is my account balance?",
        "Show my recent transactions",
        "How much did I spend this month?",
        "How much budget do I have left?",
        "What is my savings rate?",
        "What is compound interest?",
        "Calculate a loan payment for 12000 at 6% over 3 years",
    ]
    for prompt in prompts:
        if st.button(prompt, use_container_width=True):
            st.session_state.pending_prompt = prompt

    st.divider()
    st.subheader("About")
    st.write("FinanceBot uses explicit rules and predefined financial knowledge. It does not use a generative AI model.")
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" in st.session_state:
    pending = st.session_state.pop("pending_prompt")
    st.session_state.messages.append({"role": "user", "content": pending})
    result = bot.respond(pending)
    st.session_state.messages.append({"role": "assistant", "content": result["response"]})

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask FinanceBot a financial question...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    result = bot.respond(user_input)
    st.session_state.messages.append({"role": "assistant", "content": result["response"]})
    st.rerun()

with st.expander("View sample financial data"):
    summary = bot.repository.get_dashboard_summary()
    c1, c2, c3 = st.columns(3)
    c1.metric("Demo balance", f"${summary['balance']:,.2f}")
    c2.metric("Monthly income", f"${summary['income']:,.2f}")
    c3.metric("Monthly expenses", f"${summary['expenses']:,.2f}")
    tx = bot.repository.get_recent_transactions(limit=20)
    if tx:
        frame = pd.DataFrame(tx)
        frame["amount"] = frame["amount"].map(lambda x: f"${x:,.2f}")
        st.dataframe(frame, use_container_width=True, hide_index=True)
    else:
        st.write("No transactions available.")
