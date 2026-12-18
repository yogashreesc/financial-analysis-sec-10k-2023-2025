"""
GFC Financial Chatbot - Streamlit web interface.

Run:
    streamlit run app.py
"""

import streamlit as st

from chatbot import FinancialChatbot

st.set_page_config(
    page_title="GFC Financial Chatbot",
    page_icon="\U0001F4B0",
    layout="centered",
)


@st.cache_resource
def get_bot() -> FinancialChatbot:
    return FinancialChatbot()


bot = get_bot()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! I am the GFC Financial Chatbot. Ask me about revenue, net income, "
                "total assets, total liabilities, or operating cash flow for Microsoft, "
                "Tesla, or Apple between FY2023 and FY2025."
            ),
        }
    ]

with st.sidebar:
    st.header("GFC Financial Chatbot")
    st.caption("BCG Virtual Experience Program - Rule-Based Prototype")
    st.markdown("**Supported companies:** Microsoft, Tesla, Apple")
    st.markdown("**Fiscal years:** 2023, 2024, 2025")
    st.markdown("**Metrics:** Revenue, Net Income, Total Assets, Total Liabilities, Operating Cash Flow")
    st.divider()
    st.markdown("**Try a question:**")
    st.markdown(
        "- What was Microsoft's revenue in 2025?\n"
        "- Compare Apple's revenue in 2024 and 2025.\n"
        "- Which company had the highest net income?\n"
        "- What about 2024?"
    )
    st.divider()
    if st.button("Clear conversation", use_container_width=True):
        bot.reset()
        st.session_state.messages = st.session_state.messages[:1]
        st.rerun()

st.title("GFC Financial Chatbot")
st.caption("Rule-based answers from official SEC Form 10-K data | USD millions")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a financial question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = bot.process(prompt)
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})
