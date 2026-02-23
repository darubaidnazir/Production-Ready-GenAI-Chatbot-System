import streamlit as st

from services.groq_service import GroqService
from core.memory import ConversationMemory
from prompts.system_prompt import SYSTEM_PROMPT
from prompts.prompt_builder import build_messages
from core.utils import format_user_input, clean_response
from config.settings import Settings
from ui.chat_ui import render_sidebar, render_chat

# Initialize services
if "memory" not in st.session_state:
    st.session_state.memory = ConversationMemory(
        max_messages=Settings.MAX_MEMORY_MESSAGES
    )

groq_service = GroqService()

# Sidebar controls
temperature, max_tokens = render_sidebar()

# Chat UI
user_input = render_chat()

if user_input:
    user_input = format_user_input(user_input)

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    st.session_state.memory.add_message("user", user_input)

    # Build messages
    messages = build_messages(
        SYSTEM_PROMPT,
        st.session_state.memory,
        user_input
    )

    with st.spinner("⚡ Thinking like a senior engineer..."):
        response = groq_service.generate_response(messages)

    response = clean_response(response)

    # Store assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.session_state.memory.add_message("assistant", response)

    st.rerun()