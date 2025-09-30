import streamlit as st
import requests
import uuid
from pathlib import Path
import base64

st.set_page_config(page_title="Chatbot", layout="wide")

st.markdown(
    """
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" 
          rel="stylesheet">
    <link rel="stylesheet" 
          href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.13.1/font/bootstrap-icons.min.css">
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <h2 style="color:#007BFF; text-align:center; margin-top:0;">
        Chatbot
    </h2>
    <hr style="height:3px; border:none; background-color:#007BFF; margin-top:10px; margin-bottom:20px;">
    """,
    unsafe_allow_html=True
)

img_path = Path("LogoAI4I-Trắng_Có_viền.png")
if img_path.exists():
    with open(img_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()
    st.markdown(
        f"""
        <style>
        .stApp::before {{
            content: "";
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: url("data:image/png;base64,{encoded}") no-repeat center center fixed;
            background-size: 60%;
            opacity: 0.025;
            z-index: 0;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
else:
    st.warning("Không tìm thấy file background.png")

st.markdown(
    """
    <style>
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 0px 12px 12px 0px;
        border: 1px solid #e0e0e0;
        position: relative;
        color: #333;
    }
    section[data-testid="stSidebar"] h3 {
        color: #007BFF;
        margin-bottom: 10px;
    }
    .sidebar-history {
        margin-top: 15px;
        padding: 10px;
        border-radius: 8px;
        background-color: #f9f9f9;
        border: 1px solid #ddd;
    }
    .sidebar-history p {
        margin: 0;
        font-size: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

with st.sidebar:
    logo_path = Path("LOGO.jpg")
    if logo_path.exists():
        with open(logo_path, "rb") as f:
            logo_encoded = base64.b64encode(f.read()).decode()
        st.markdown(
            f"""
            <div class="text-center mb-3">
                <img src="data:image/png;base64,{logo_encoded}" width="90" class="rounded-circle shadow-sm">
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        """
        <div class="card mb-3 shadow-sm">
            <div class="list-group list-group-flush">
                <a href="#" class="list-group-item list-group-item-action">
                    <i class="bi bi-pencil-square"></i>Đoạn chat mới
                </a>
                <a href="#" class="list-group-item list-group-item-action">
                    <i class="bi bi-search"></i>Tìm kiếm đoạn chat
                </a>
                <a href="#" class="list-group-item list-group-item-action">
                    <i class="bi bi-image"></i>Thư viện
                </a>
                <a href="#" class="list-group-item list-group-item-action d-flex justify-content-between align-items-center">
                    <span><i class="bi bi-folder"></i>Dự án</span>
                    <span class="badge bg-primary rounded-pill">Mới</span>
                </a>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<h5 class='text-primary'>History</h5>", unsafe_allow_html=True)

    if "topics" not in st.session_state:
        st.session_state.topics = []

    if st.session_state.topics:
        st.markdown('<div class="card p-2 shadow-sm">', unsafe_allow_html=True)
        for t in st.session_state.topics:
            st.markdown(f"<p style='margin:4px 0;'>• {t}</p>", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("Chưa có lịch sử hội thoại.")

API_URL = "http://localhost:8000/chat"

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

def send_message(message):
    payload = {"session_id": st.session_state.session_id, "message": message}
    try:
        response = requests.post(API_URL, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        bot_reply = data["response"]
        st.session_state.chat_history.append({"user": message, "bot": bot_reply})
        return bot_reply
    except Exception as e:
        return f"Error: {e}"

for msg in st.session_state.chat_history:
    with st.chat_message("user"):
        st.markdown(msg["user"])
    with st.chat_message("assistant"):
        st.markdown(msg["bot"])

user_input = st.chat_input("Your message:")
if user_input and user_input.strip():
    if user_input.strip() not in st.session_state.topics:
        st.session_state.topics.append(user_input.strip())
    send_message(user_input.strip())
    st.rerun()