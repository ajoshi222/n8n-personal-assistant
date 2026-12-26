from datetime import datetime, timedelta, timezone
import os
import uuid
import requests
import streamlit as st

import streamlit.components.v1 as components

def render_voice_mic():
    components.html(
        """
        <div style="display:flex;align-items:center;gap:10px;font-family:sans-serif;">
          <button id="micBtn" type="button"
            style="padding:8px 14px;border-radius:999px;border:1px solid #EAE1DC;background:#FFFFFF;color:#1F1E1C;cursor:pointer;font-size:14px;">
            🎙️ Speak
          </button>
          <span id="micStatus" style="font-size:13px;color:#6E6A63;"></span>
        </div>
        <script>
          const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
          const btn = document.getElementById("micBtn");
          const status = document.getElementById("micStatus");

          if (!SpeechRecognition) {
            btn.disabled = true;
            status.textContent = "Browser voice input supported nahi hai (Chrome use karo).";
          } else {
            const rec = new SpeechRecognition();
            rec.lang = "en-IN"; // Hindi+English ke liye "hi-IN" ya "en-IN"
            rec.interimResults = false;

            btn.onclick = () => {
              status.textContent = "Listening...";
              rec.start();
            };

            rec.onresult = (event) => {
              const transcript = event.results[0][0].transcript;
              status.textContent = "Sent: " + transcript;
              const url = new URL(window.parent.location.href);
              url.searchParams.set("voice", transcript);
              window.parent.history.replaceState({}, "", url.toString());
            };

            rec.onerror = (e) => {
              status.textContent = "Mic error: " + e.error;
            };
          }
        </script>
        """,
        height=48,
    )
st.set_page_config(
    page_title="Personal Assistant",
    page_icon="✦",
    layout="centered",
)

WEBHOOK_URL = (
    os.getenv("N8N_WEBHOOK_URL")
    or st.secrets.get("N8N_WEBHOOK_URL", "")
    if hasattr(st, "secrets")
    else os.getenv("N8N_WEBHOOK_URL", "")
)

IG_GRADIENT = "linear-gradient(135deg, #F58529 0%, #DD2A7B 52%, #8134AF 100%)"


def get_greeting() -> str:
    ist_now = datetime.now(timezone(timedelta(hours=5, minutes=30)))
    hour = ist_now.hour
    if 5 <= hour < 12:
        return "Good morning, Ankit"
    if 12 <= hour < 17:
        return "Good afternoon, Ankit"
    if 17 <= hour < 22:
        return "Good evening, Ankit"
    return "Good night, Ankit"


st.markdown(
    f"""
    <style>
      .stApp {{
        background-color: #FAF7F2;
        color: #1F1E1C;
      }}
      .block-container {{
        max-width: 820px;
        padding-top: 2.2rem;
        padding-bottom: 6.5rem;
      }}
      .insta-avatar {{
        width: 44px;
        height: 44px;
        border-radius: 14px;
        background: {IG_GRADIENT};
        color: #FFFFFF;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 1.25rem;
        box-shadow: 0 10px 24px rgba(221, 42, 123, 0.22);
        margin-bottom: 0.65rem;
      }}
      .claude-header {{
        text-align: center;
        margin-bottom: 1.8rem;
      }}
      .claude-title {{
        font-family: 'Newsreader', Georgia, serif;
        font-size: 2.2rem;
        font-weight: 500;
        letter-spacing: -0.02em;
        color: #1F1E1C;
        margin: 0;
      }}
      .claude-sub {{
        color: #6E6A63;
        font-size: 0.94rem;
        margin-top: 0.35rem;
      }}
      [data-testid="stChatMessage"] {{
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        padding: 0.35rem 0 !important;
      }}
      .user-bubble {{
        background: {IG_GRADIENT};
        color: #FFFFFF;
        border-radius: 18px 18px 4px 18px;
        padding: 0.85rem 1.12rem;
        margin-left: auto;
        max-width: 80%;
        font-size: 0.95rem;
        line-height: 1.55;
        box-shadow: 0 10px 22px rgba(221, 42, 123, 0.18);
      }}
      .assistant-bubble {{
        background-color: #FFFFFF;
        border: 1px solid #EAE1DC;
        color: #1F1E1C;
        border-radius: 18px;
        padding: 1rem 1.2rem;
        font-size: 0.96rem;
        line-height: 1.65;
        box-shadow: 0 6px 18px rgba(31, 30, 28, 0.04);
      }}
      .agent-badge {{
        display: inline-block;
        margin-top: 0.65rem;
        padding: 0.18rem 0.6rem;
        border-radius: 999px;
        font-size: 0.74rem;
        color: #6E6A63;
        background-color: #F4EFEA;
        border: 1px solid #E7DFD7;
      }}
    </style>
    """,
    unsafe_allow_html=True,
)

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())[:8]

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

with st.sidebar:
    st.markdown("### ✦ Workspace")
    st.caption(f"Session `{st.session_state.session_id}`")
    presets = [
        ("💰 Expense summary", "Give me a summary of my recent expenses."),
        ("✅ Pending tasks", "List my pending tasks."),
        ("📧 Email digest", "Summarize my unread important emails."),
        ("📅 Today's schedule", "What is on my calendar today?"),
    ]
    for label, prompt_text in presets:
        if st.button(label, use_container_width=True):
            st.session_state.pending_prompt = prompt_text
            st.rerun()

    st.divider()
    if st.button("New chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.session_id = str(uuid.uuid4())[:8]
        st.session_state.pending_prompt = None
        st.rerun()


def call_n8n_agent(message: str) -> str:
    if not WEBHOOK_URL:
        return "Webhook URL configured is not `N8N_WEBHOOK_URL` secret or env should be set"
    try:
        response = requests.post(
            WEBHOOK_URL,
            json={
                "chatInput": message,
                "message": message,
                "sessionId": st.session_state.session_id,
            },
            timeout=60,
        )
        response.raise_for_status()
        data = (
            response.json()
            if "application/json" in response.headers.get("content-type", "")
            else response.text
        )
        if isinstance(data, list) and data:
            data = data[0]
        if isinstance(data, dict):
            return (
                data.get("output")
                or data.get("text")
                or data.get("response")
                or data.get("message")
                or str(data)
            )
        return str(data)
    except Exception as exc:
        return f"n8n agent is not connect: `{exc}`"


if not st.session_state.messages:
    greeting = get_greeting()
    st.markdown(
        f"""
        <div class="claude-header">
          <div class="insta-avatar">✦</div>
          <h1 class="claude-title">{greeting}</h1>
          <p class="claude-sub">Connected to your n8n agent for expenses, Gmail, Calendar, Notes, and Tasks.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

for msg in st.session_state.messages:
    role = msg["role"]
    content = msg["content"]
    if role == "user":
        st.markdown(f'<div class="user-bubble">{content}</div>', unsafe_allow_html=True)
    else:
        with st.chat_message("assistant", avatar=None):
            st.markdown(
                f'<div class="assistant-bubble">{content}</div>',
                unsafe_allow_html=True,
            )

voice_text = st.query_params.get("voice")
if voice_text and voice_text != st.session_state.get("last_voice_prompt"):
    st.session_state.last_voice_prompt = voice_text
    st.session_state.pending_prompt = voice_text
    st.query_params.clear()

typed_prompt = st.chat_input("Message Personal Assistant...")
prompt = st.session_state.pending_prompt or typed_prompt
if st.session_state.pending_prompt:
    st.session_state.pending_prompt = None

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.markdown(f'<div class="user-bubble">{prompt}</div>', unsafe_allow_html=True)

    with st.chat_message("assistant", avatar=None):
        with st.spinner("Thinking..."):
            reply = call_n8n_agent(prompt)
        st.markdown(
            f'<div class="assistant-bubble">{reply}<div class="agent-badge">Generated by n8n Agent</div></div>',
            unsafe_allow_html=True,
        )

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()
