import base64
import os
import time

import speech_recognition as sr
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from streamlit_mic_recorder import mic_recorder

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Gallactus.ai",
    page_icon="🌌",
    layout="wide"
)

# ---------------- GROQ ----------------
# Works both locally (.env file) and on Streamlit Community Cloud (Secrets).

load_dotenv()

api_key = os.getenv("GROQ_API_KEY") or st.secrets.get("GROQ_API_KEY")

if not api_key:
    st.error(
        "⚠️ GROQ_API_KEY not found. Add it to a local .env file "
        "or to your Streamlit Cloud app's Secrets."
    )
    st.stop()

client = Groq(api_key=api_key)

# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------------- PREMIUM COSMIC CSS ----------------

st.markdown("""
<style>

.stApp{
background:
radial-gradient(circle at 15% 20%, rgba(125,0,255,0.35), transparent 25%),
radial-gradient(circle at 85% 10%, rgba(0,140,255,0.30), transparent 25%),
radial-gradient(circle at 60% 85%, rgba(255,0,200,0.20), transparent 30%),
linear-gradient(135deg,#020412,#05091d,#0b1028,#160b2e);
color:white;
}

h1{
text-align:center;
font-size:4rem;
color:white;
text-shadow:0 0 35px #b84cff;
}

[data-testid="stSidebar"]{
background:rgba(5,8,25,0.9);
backdrop-filter:blur(20px);
}

[data-testid="stChatMessage"]{
background:rgba(20,20,40,0.5);
border-radius:25px;
padding:15px;
margin-bottom:15px;
backdrop-filter:blur(20px);
border:1px solid rgba(180,100,255,0.15);
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------

st.title("🌌 Gallactus.ai")
st.caption("Your Cosmic AI Companion")

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("🌌 Gallactus.ai")

    st.caption("Cosmos Powered AI")

    st.divider()

    uploaded_image = st.file_uploader(
        "🖼 Upload Image",
        type=["png","jpg","jpeg"]
    )

    uploaded_video = st.file_uploader(
        "🎥 Upload Video",
        type=["mp4","mov"]
    )

    uploaded_audio = st.file_uploader(
        "🎵 Upload Audio",
        type=["mp3","wav"]
    )

    

image_data = None

if uploaded_image:

    st.image(uploaded_image)

    image_bytes = uploaded_image.getvalue()

    base64_image = base64.b64encode(
        image_bytes
    ).decode()

    image_data = (
        "data:image/jpeg;base64,"
        + base64_image
    )

if uploaded_video:
    st.video(uploaded_video)

if uploaded_audio:
    st.audio(uploaded_audio)

with st.sidebar:

    st.divider()

    if st.button("✨ New Chat"):

        if len(st.session_state.messages) > 0:

            st.session_state.chat_history.append(
                st.session_state.messages.copy()
            )

        st.session_state.messages = []

        st.rerun()

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.subheader("📜 Chat History")

    for i, chat in enumerate(st.session_state.chat_history):

        if st.button(f"Conversation {i+1}"):

            st.session_state.messages = chat

            st.rerun()

    # ---------------- SHOW OLD CHATS ----------------

for msg in st.session_state.messages:

    avatar = "🧑" if msg["role"] == "user" else "🌌"

    with st.chat_message(
        msg["role"],
        avatar=avatar
    ):
        st.markdown(
            msg["content"]
        )

# ---------------- VOICE INPUT ----------------

st.divider()

audio = mic_recorder(
    start_prompt="🎤 Start Recording",
    stop_prompt="⏹ Stop Recording",
    key="mic"
)

voice_prompt = ""

if audio:

    recognizer = sr.Recognizer()

    try:

        with open(
            "temp.wav",
            "wb"
        ) as f:

            f.write(
                audio["bytes"]
            )

        with sr.AudioFile(
            "temp.wav"
        ) as source:

            data = recognizer.record(
                source
            )

        voice_prompt = recognizer.recognize_google(
            data
        )

        st.success(
            "🎙 You said: " +
            voice_prompt
        )

    except Exception as e:

        st.error(
            f"Could not recognize speech: {e}"
        )
    finally:
        if os.path.exists("temp.wav"):
            os.remove("temp.wav")

# ---------------- TEXT INPUT ----------------

typed_prompt = st.chat_input(
    "Ask anything..."
)

prompt = (
    typed_prompt
    if typed_prompt
    else voice_prompt
)

# ---------------- AI RESPONSE ----------------

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message(
        "user",
        avatar="🧑"
    ):

        st.markdown(
            prompt
        )

    with st.chat_message(
    "assistant",
    avatar="🌌"
):
  
     if image_data:

        response = client.chat.completions.create(

            model="meta-llama/llama-4-scout-17b-16e-instruct",

            messages=[

                {
                    "role": "user",

                    "content": [

                        {
                            "type": "text",
                            "text": prompt
                        },

                        {
                            "type": "image_url",

                            "image_url": {
                                "url": image_data
                            }
                        }

                    ]
                }

            ]

        )

     else:

        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=st.session_state.messages

        )


    answer = response.choices[0].message.content

    placeholder = st.empty()

    full_response = ""

    for word in answer.split():

        full_response += word + " "

        placeholder.markdown(
            full_response
        )

        time.sleep(
            0.02
        )

    st.session_state.messages.append(

        {

            "role": "assistant",

            "content": answer

        }

    )
