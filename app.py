import uuid
from datetime import datetime, timezone, timedelta
import requests
import streamlit as st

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

st.set_page_config(
    page_title="Personal Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

IG_GRADIENT = "linear-gradient(135deg, #F58529 0%, #DD2A7B 52%, #8134AF 100%)"

st.markdown(
    f"""
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500&family=Inter:wght@400;500;600&display=swap');

      .stApp {{
        background:
          radial-gradient(circle at 12% 6%, rgba(245, 133, 41, 0.10), transparent 36%),
          radial-gradient(circle at 88% 12%, rgba(129, 52, 175, 0.10), transparent 40%),
          #FAF9F5;
        color: #1F1E1C;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      }}

      [data-testid="stSidebar"] {{
        background-color: #F6F1EC !important;
        border-right: 1px solid #E9DFD8;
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
        font-weight: 600;
        color: #C13584;
        background: rgba(221, 42, 123, 0.09);
      }}

      div.stButton > button {{
        width: 100%;
        text-align: left;
        background-color: #FAF9F5;
        color: #2B2926;
        border: 1px solid #E4D8D2;
        border-radius: 12px;
        padding: 0.56rem 0.78rem;
        font-size: 0.88rem;
        transition: all 0.16s ease;
      }}
      div.stButton > button:hover {{
        border-color: #DD2A7B;
        background-color: #FFFFFF;
        color: #1F1E1C;
      }}

      [data-testid="stChatInput"] {{
        border-radius: 20px !important;
        padding: 2px !important;
        background: {IG_GRADIENT} !important;
      }}
      [data-testid="stChatInput"] > div {{
        background-color: #FFFFFF !important;
        border-radius: 18px !important;
      }}
      [data-testid="stChatInput"] textarea {{
        color: #1F1E1C !important;
      }}
    </style>
    """,
    unsafe_allow_html=True,
)

WEBHOOK_URL = st.secrets.get("N8N_WEBHOOK_URL", "")
if not WEBHOOK_URL:
    st.error("`N8N_WEBHOOK_URL` missing in Streamlit Secrets.")
    st.stop()

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())[:8]
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.markdown(
        f"""
        <div style="display:flex;align-items:center;gap:0.65rem;margin-bottom:0.4rem;">
          <div class="insta-avatar" style="width:36px;height:36px;border-radius:11px;font-size:1rem;margin:0;">✦</div>
          <div>
            <div style="font-weight:600;font-size:0.98rem;">Workspace</div>
            <div style="font-size:0.76rem;color:#6E6A63;">Session `{st.session_state.session_id}`</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    presets = {
        "💰 Expense summary": "Show my recent expenses and total spend.",
        "✅ Pending tasks": "List all my pending tasks.",
        "📧 Email digest": "Summarize my latest important emails.",
        "📅 Today's schedule": "What events do I have on my calendar today?",
    }
    queued_prompt = None
    for label, text in presets.items():
        if st.button(label, key=label):
            queued_prompt = text

    st.divider()
    if st.button("New chat", key="new_chat"):
        st.session_state.messages = []
        st.session_state.session_id = str(uuid.uuid4())[:8]
        st.rerun()
greeting = get_greeting()
st.markdown(
    f"""
    <div class="claude-header">
      <div class="insta-avatar">🤖</div>
      <h1 class="claude-title">{greeting}</h1>
      <p class="claude-sub">Connected to your n8n agent for expenses, Gmail, Calendar, Notes, and Tasks.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
    <div class="claude-header">
      <div class="insta-avatar">✦</div>
      <h1 class="claude-title">How can I help today?</h1>
      <p class="claude-sub">Connected to your n8n agent for expenses, Gmail, Calendar, Notes, and Tasks.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'<div class="user-bubble">{msg["content"]}</div>', unsafe_allow_html=True)
    else:
        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(
                f'<div class="assistant-bubble">{msg["content"]}<div class="agent-badge">Generated by n8n Agent</div></div>',
                unsafe_allow_html=True,
            )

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

typed_prompt = st.chat_input("Message Personal Assistant...")
prompt = queued_prompt or typed_prompt

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.markdown(f'<div class="user-bubble">{prompt}</div>', unsafe_allow_html=True)

    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking..."):
            try:
                res = requests.post(
                    WEBHOOK_URL,
                    json={"message": prompt, "sessionId": st.session_state.session_id},
                    timeout=90,
                )
                res.raise_for_status()
                data = res.json() if "application/json" in res.headers.get("content-type", "") else res.text
                if isinstance(data, list) and data:
                    first = data[0]
                    reply = first.get("output") or first.get("response") or first.get("text") or str(first)
                elif isinstance(data, dict):
                    reply = data.get("output") or data.get("response") or data.get("text") or str(data)
                else:
                    reply = str(data)
            except Exception as exc:
                reply = f"Webhook error: `{exc}`"
        with st.chat_message("assistant", avatar="🤖"):
                st.markdown(
                f'<div class="assistant-bubble">{reply}<div class="agent-badge">Generated by n8n Agent</div></div>',
                unsafe_allow_html=True,
            )
                                    

    st.session_state.messages.append({"role": "assistant", "content": reply})
