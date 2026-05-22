import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS

st.set_page_config(page_title="Language Translator")

st.title("🌍 AI Language Translation Tool")

languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "German": "de"
}

source_lang = st.selectbox(
    "Select Source Language",
    list(languages.keys())
)

target_lang = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)

text = st.text_area("Enter Text")

if st.button("Translate"):
    translated = GoogleTranslator(
        source=languages[source_lang],
        target=languages[target_lang]
    ).translate(text)

    st.subheader("Translated Text")
    st.success(translated)

    tts = gTTS(
        text=translated,
        lang=languages[target_lang]
    )

    tts.save("voice.mp3")

    audio_file = open("voice.mp3", "rb")
    audio_bytes = audio_file.read()

    st.audio(audio_bytes, format="audio/mp3")