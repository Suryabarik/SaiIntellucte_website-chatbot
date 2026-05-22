import streamlit as st
import requests
import time
import speech_recognition as sr

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="SAIntellect AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------

st.markdown(
    """
    <style>

    .stApp{
        background: linear-gradient(to right, #dfe9f3, #ffffff);
    }

    .title{
        text-align:center;
        font-size:42px;
        font-weight:bold;
        color:#1f2937;
        margin-bottom:5px;
    }

    .subtitle{
        text-align:center;
        color:gray;
        margin-bottom:25px;
    }

    .user-message{
        background:#2563eb;
        color:white;
        padding:12px;
        border-radius:12px;
        margin-top:10px;
        margin-left:80px;
        animation: fadeIn 0.5s ease-in;
    }

    .bot-message{
        background:white;
        color:black;
        padding:12px;
        border-radius:12px;
        margin-top:10px;
        margin-right:80px;
        border:1px solid #ddd;
        animation: fadeIn 0.5s ease-in;
    }

    @keyframes fadeIn{
        from{
            opacity:0;
            transform:translateY(10px);
        }

        to{
            opacity:1;
            transform:translateY(0px);
        }
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.markdown(
    """
    <div class="title">
        🤖 SAIntellect AI Assistant
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle">
        Live Website AI Chatbot with Voice Assistant
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------
# SESSION STATE
# ---------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------------------------------
# DISPLAY CHAT HISTORY
# ---------------------------------------------------

for message in st.session_state.messages:

    if message["role"] == "user":

        st.markdown(
            f"""
            <div class="user-message">
                👤 {message['content']}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f"""
            <div class="bot-message">
                🤖 {message['content']}
            </div>
            """,
            unsafe_allow_html=True
        )

# ---------------------------------------------------
# SPEECH TO TEXT
# ---------------------------------------------------

def listen_voice():

    recognizer = sr.Recognizer()

    try:

        with sr.Microphone() as source:

            st.info("🎤 Listening... Speak now")

            recognizer.adjust_for_ambient_noise(source)

            audio = recognizer.listen(source)

        text = recognizer.recognize_google(audio)

        return text

    except Exception as e:

        st.error(f"Voice Error: {str(e)}")

        return None

# ---------------------------------------------------
# TEXT TO SPEECH
# ---------------------------------------------------

def autoplay_audio(text):

    js_code = f"""
    <script>

    var speech = new SpeechSynthesisUtterance();

    speech.text = `{text}`;

    speech.volume = 1;

    speech.rate = 1;

    speech.pitch = 1;

    speech.lang = 'en-US';

    window.speechSynthesis.speak(speech);

    </script>
    """

    st.components.v1.html(js_code, height=0)

# ---------------------------------------------------
# INPUT SECTION
# ---------------------------------------------------

col1, col2 = st.columns([4,1])

with col1:

    question = st.chat_input(
        "Ask about SAIntellect..."
    )

with col2:

    voice_button = st.button("🎤")

# ---------------------------------------------------
# VOICE INPUT
# ---------------------------------------------------

if voice_button:

    voice_text = listen_voice()

    if voice_text:

        question = voice_text

        st.success(f"You said: {voice_text}")

# ---------------------------------------------------
# PROCESS QUESTION
# ---------------------------------------------------

if question:

    # Save User Message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # Show User Message

    st.markdown(
        f"""
        <div class="user-message">
            👤 {question}
        </div>
        """,
        unsafe_allow_html=True
    )

    # Loading Animation

    with st.spinner("🤖 Thinking..."):

        time.sleep(1)

        try:

            response = requests.post(
                "http://127.0.0.1:8000/chat",
                json={
                    "question": question
                }
            )

            data = response.json()

            answer = data["answer"]

        except Exception as e:

            answer = f"Backend connection error: {str(e)}"

    # Save Bot Response

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # Typing Animation

    placeholder = st.empty()

    full_response = ""

    for char in answer:

        full_response += char

        placeholder.markdown(
            f"""
            <div class="bot-message">
                🤖 {full_response}
            </div>
            """,
            unsafe_allow_html=True
        )

        time.sleep(0.01)

    # Voice Output

    autoplay_audio(answer)
    