import streamlit as st
import time
from gtts import gTTS
import tempfile

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Smart Chatbot", layout="centered")

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "theme" not in st.session_state:
    st.session_state.theme = "light"

# ---------------- THEME TOGGLE ----------------
st.sidebar.title("⚙️ Settings")

if st.sidebar.toggle("🌙 Dark Mode"):
    st.session_state.theme = "dark"
else:
    st.session_state.theme = "light"

# ---------------- CSS THEMES ----------------
if st.session_state.theme == "dark":
    bg = "#0f172a"
    user_bg = "#2563eb"
    bot_bg = "#dc2626"
    text = "white"
else:
    bg = "#f5f7fb"
    user_bg = "#3b82f6"
    bot_bg = "#ef4444"
    text = "black"

st.markdown(f"""
<style>
body {{
    background-color: {bg};
}}
.chat {{
    max-width: 800px;
    margin: auto;
}}
.user {{
    background: {user_bg};
    color: white;
    padding: 12px;
    border-radius: 18px 18px 4px 18px;
    margin: 8px 0;
    text-align: right;
}}
.bot {{
    background: {bot_bg};
    color: white;
    padding: 12px;
    border-radius: 18px 18px 18px 4px;
    margin: 8px 0;
}}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<h2 style='text-align:center;'>🤖 Smart Real-Time Chatbot</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Dark Mode • Voice • Export • Animation</p>", unsafe_allow_html=True)

# ---------------- BOT LOGIC ----------------
def bot_reply(text):
    t = text.lower()
    if "hello" in t or "hi" in t:
        return "Hello! How can I help you today?"
    elif "how are you" in t:
        return "I am doing great. Thanks for asking!"
    elif "python" in t:
        return "Python is a powerful language used in AI, web development, and data science."
    elif "ai" in t:
        return "Artificial Intelligence allows machines to think and learn like humans."
    elif "help" in t:
        return "Sure! Ask me anything about Python, AI, or learning."
    else:
        return "That’s interesting! Tell me more."

# ---------------- DISPLAY CHAT ----------------
st.markdown("<div class='chat'>", unsafe_allow_html=True)

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"<div class='user'>{msg['content']}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot'>{msg['content']}</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- INPUT ----------------
user_input = st.text_input("Type your message")

col1, col2, col3 = st.columns(3)

# ---------------- SEND MESSAGE ----------------
with col1:
    if st.button("🚀 Send"):
        if user_input.strip():
            st.session_state.messages.append(
                {"role": "user", "content": user_input}
            )

            with st.spinner("Bot is typing..."):
                time.sleep(1.5)

            reply = bot_reply(user_input)

            st.session_state.messages.append(
                {"role": "assistant", "content": reply}
            )
            st.rerun()

# ---------------- CLEAR CHAT ----------------
with col2:
    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ---------------- EXPORT CHAT ----------------
with col3:
    if st.session_state.messages:
        chat_text = ""
        for m in st.session_state.messages:
            role = "You" if m["role"] == "user" else "Bot"
            chat_text += f"{role}: {m['content']}\n"

        st.download_button(
            "⬇️ Export Chat",
            chat_text,
            file_name="chat_history.txt"
        )

# ---------------- VOICE OUTPUT ----------------
if st.session_state.messages:
    last_bot_msg = st.session_state.messages[-1]
    if last_bot_msg["role"] == "assistant":
        if st.button("🔊 Play Bot Voice"):
            tts = gTTS(last_bot_msg["content"])
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
                tts.save(f.name)
                st.audio(f.name, format="audio/mp3")
