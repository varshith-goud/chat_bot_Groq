
import streamlit as st
from chat_bot import bot, messages
from threading import Lock

st.set_page_config(
    page_title="Varsh AI",
    page_icon="✨",
    layout="centered"
)

@st.cache_resource
def get_lock():
    return Lock()

# Initialize session-specific conversation
if "history" not in st.session_state:
    st.session_state.history = [messages[0].copy()]

if "chat" not in st.session_state:
    st.session_state.chat = [
        {
            "role": "assistant",
            "content": "Hey! 👋 I'm Varsh AI. How can I help you today?"
        }
    ]

# Sidebar
with st.sidebar:
    st.title("✨ Varsh AI")
    st.caption("Your personal AI assistant")

    if st.button("＋ New Chat", use_container_width=True):
        st.session_state.history = [messages[0].copy()]
        st.session_state.chat = [
            {
                "role": "assistant",
                "content": "Hey! 👋 How can I help you today?"
            }
        ]
        st.rerun()

    st.divider()

    st.subheader("Model Information")
    st.info("GPT OSS 20B")
    st.caption("Powered by Groq")

    st.metric(
        "Messages",
        len(st.session_state.chat)
    )

    st.divider()
    st.caption("Varsh AI · Version 1.0")

# Header
st.title("✨ Varsh AI")
st.caption("Think. Learn. Create. Explore.")
st.divider()

# Display previous messages
for message in st.session_state.chat:
    avatar = "✨" if message["role"] == "assistant" else "👤"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Ask Varsh AI anything..."):

    st.session_state.chat.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="✨"):

        with st.spinner("Varsh AI is thinking..."):
            try:
                # Reuse existing backend safely
                with get_lock():
                    messages[:] = [
                        m.copy() for m in st.session_state.history
                    ]

                    response = bot(prompt)

                    st.session_state.history = [
                        m.copy() for m in messages
                    ]

                st.markdown(response)

                st.session_state.chat.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:
                st.error("Unable to generate a response.")
                st.caption(str(e))
