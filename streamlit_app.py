import streamlit as st
from orchestrator.orchestrator import orchestrate

# Page config
st.set_page_config(
    page_title="Bengaluru House Price Assistant",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 Bengaluru House Price Assistant")
st.caption("Ask about house prices or real estate trends in Bengaluru")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Chat input
user_input = st.chat_input("Type your question here...")

if user_input:
    # Add user message
    st.session_state.chat_history.append(
        {"role": "user", "content": user_input}
    )

    # Call backend orchestrator
    response = orchestrate(user_input)

    # Decide what to show
    if response["response_type"] == "clarification":
        assistant_message = response["message"]
    else:
        assistant_message = response["message"]

    # Add assistant message
    st.session_state.chat_history.append(
        {"role": "assistant", "content": assistant_message}
    )

# Render chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
