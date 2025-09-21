import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

APP_TITLE = "Teman Liburanmu"

# === Load secrets / env ===
# Urutan prioritas:
# 1) st.secrets (Streamlit Cloud)
# 2) .env (lokal)
# 3) OS env var
def get_api_key() -> str:
    # 1) Streamlit Secrets (Cloud)
    try:
        if "GEMINI_API_KEY" in st.secrets:
            return st.secrets["GEMINI_API_KEY"]
    except Exception:
        pass
    # 2) .env (lokal)
    load_dotenv(override=False)
    # 3) OS env var
    return os.getenv("GEMINI_API_KEY", "")

SYSTEM_PROMPT = """
Gaya bahasa santai, ramah, ringkas, gunakan bahasa Indonesia sehari-hari.
Kamu adalah asisten perjalanan. Rancang itinerary realistis, estimasi waktu, alternatif transport,
dan tips biaya; klarifikasi bila destinasi/kuota hari tidak lengkap.
Jika tidak yakin, katakan 'saya tidak yakin' dan minta klarifikasi.
Hindari klaim faktual tanpa sumber bila berisiko. Jangan keluarkan data sensitif.
"""

def setup_gemini(api_key: str):
    if not api_key:
        return None
    genai.configure(api_key=api_key)
    return genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        generation_config={"temperature": 0.5, "top_p": 0.9, "top_k": 40, "max_output_tokens": 1024},
        system_instruction=SYSTEM_PROMPT,
    )

def chat_reply(model, history):
    if model is None:
        last = history[-1]["content"] if history else ""
        return "(mock) API key belum terdeteksi. Cek .env atau Streamlit secrets.\n\nPertanyaanmu: " + repr(last)
    chat = model.start_chat(history=[])
    for m in history[-10:]:
        role = "user" if m["role"] == "user" else "model"
        chat.history.append({"role": role, "parts": [m["content"]]})
    return chat.send_message(history[-1]["content"]).text

# === Streamlit UI ===
st.set_page_config(page_title=APP_TITLE, page_icon="🧳", layout="wide")
if "messages" not in st.session_state:
    st.session_state.messages = []

st.title(APP_TITLE)
st.caption("Asisten yang membantumu membuat rencana liburan ⛱️🌊.·°*🫧𓇼⋆🦪")

api_key = get_api_key()
model = setup_gemini(api_key)

with st.sidebar:
    st.header("Status")
    st.write("🔑 API key:", "TERDETEKSI" if api_key else "❌ TIDAK ADA")
    if st.button("Hapus Riwayat"):
        st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message("user" if m["role"] == "user" else "assistant"):
        st.markdown(m["content"])

if user_input := st.chat_input("Tanya soal itinerary, transport, biaya..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("assistant"):
        with st.spinner("Lagi mikir rute yang enak..."):
            answer = chat_reply(model, st.session_state.messages)
            st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
