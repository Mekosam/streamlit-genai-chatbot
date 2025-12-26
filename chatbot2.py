import os
from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

#streamlit page setup

st.set_page_config(
    page_title="💬 | ChatChatbot",
    page_icon="🤖",
    layout="centered",
)
st.title("🗨 Generative AI Chatbot")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Custom CSS for chat bubbles and floating input
st.markdown("""
<style>
.user-msg {
    background-color: #DCF8C6;
    color: black;
    padding: 10px;
    border-radius: 15px;
    max-width: 60%;
    margin-left: auto;
    margin-bottom: 5px;
}
.bot-msg {
    background-color: #f1f0f0;
    color: black;
    padding: 10px;
    border-radius: 15px;
    max-width: 60%;
    margin-right: auto;
    margin-bottom: 5px;
}
.input-container {
    position: fixed;
    bottom: 0;
    left: 0;
    width: 100%;
    padding: 10px;
    background-color: white;
    box-shadow: 0 -2px 5px rgba(0,0,0,0.1);
    display: flex;
    z-index: 100;
}
.input-container input {
    flex: 1;
    border-radius: 20px;
    padding: 10px 15px;
    border: 1px solid #ccc;
}
.send-btn {
    background-color: black;
    color: white;
    border-radius: 50%;
    padding: 10px 15px;
    margin-left: 5px;
    cursor: pointer;
}
.chat-history {
    padding-bottom: 70px;  /* Give space for floating input */
}
</style>
""", unsafe_allow_html=True)

# Chat history container with bottom padding
st.markdown('<div class="chat-history">', unsafe_allow_html=True)
for message in st.session_state.chat_history:
    role = message["role"]
    content = message["content"]
    if role == "user":
        st.markdown(f'<div class="user-msg">{content}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-msg">{content}</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Initialize LLM
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.0)

# Floating input container
st.markdown('<div class="input-container">', unsafe_allow_html=True)
cols = st.columns([0.95, 0.05])
user_input = cols[0].text_input("", key="user_input_box", placeholder="Ask Jyoshna here...")
send_button = cols[1].button("➤")
st.markdown('</div>', unsafe_allow_html=True)

# Handle message submission
if send_button and user_input.strip() != "":
    # Append user message
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    # Bot response
    response = llm.invoke(
        input=[{"role": "system", "content": "You are a helpful assistant"}, *st.session_state.chat_history]
    )
    st.session_state.chat_history.append({"role": "assistant", "content": response.content})

    # Rerun to refresh chat display
    st.experimental_rerun()
