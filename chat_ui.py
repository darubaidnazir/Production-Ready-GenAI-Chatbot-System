import streamlit as st

def render_sidebar():
    st.sidebar.title("⚙️ Settings")

    temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.5)
    max_tokens = st.sidebar.slider("Max Tokens", 100, 2000, 512)

    if st.sidebar.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.session_state.memory.clear()

    return temperature, max_tokens


def render_chat():
    st.title("💻 DevAssist-Groq")
    st.caption("Your AI Developer Assistant")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("Ask anything about code, debugging, APIs...")

    return user_input