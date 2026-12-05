import streamlit as st
from bot import FAQBot

st.title("💬 FAQ Chatbot")


@st.cache_resource
def load_bot():
    return FAQBot()


bot = load_bot()
if "history" not in st.session_state:
    st.session_state.history = []

for role, msg in st.session_state.history:
    st.chat_message(role).write(msg)

if q := st.chat_input("Ask a question..."):
    ans, score = bot.answer(q)
    st.chat_message("user").write(q)
    st.chat_message("assistant").write(ans)
    st.session_state.history += [("user", q), ("assistant", ans)]