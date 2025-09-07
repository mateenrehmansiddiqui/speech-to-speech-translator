import streamlit as st
import tempfile

from utils.lang_utils import LANGUAGE_MAP, NLLB_LANG_MAP, detect_language
from utils.transcription_utils import transcribe_audio
from utils.nllb_utils import load_nllb_model, translate_text
from utils.tts_utils import load_tts_model, synthesize_speech

# Load models once
tokenizer, model = load_nllb_model()

st.set_page_config(page_title="🎙️ Speech-to-Speech Translator", layout="centered")
st.title("🎙️ Speech-to-Speech Translator")
st.write("Record your speech below and hear it back in your chosen language.")

# Target language dropdown
target_code = st.selectbox(
    "Select translation language:",
    options=list(NLLB_LANG_MAP.keys()),
    format_func=lambda code: LANGUAGE_MAP.get(code, code),
    index=list(NLLB_LANG_MAP.keys()).index("en")  # default English
)

# Audio input
audio_file = st.audio_input("Record your speech:")

if audio_file:
    st.audio(audio_file)

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        tmp.write(audio_file.read())
        tmp_path = tmp.name

    transcription = transcribe_audio(tmp_path)
    detected_code, detected_lang = detect_language(transcription)

    st.text_area("Transcription:", value=transcription, height=200)
    st.success(f"🌍 Detected Language: {detected_lang}")

    if detected_code in NLLB_LANG_MAP:
        if detected_code == target_code:
            st.info("Source and target are the same. Skipping translation.")
        else:
            translation = translate_text(transcription, detected_code, target_code, tokenizer, model)
            st.text_area("Translated Text:", value=translation, height=200)

            tts = load_tts_model(target_code)
            tts_file = synthesize_speech(tts, translation)

            st.write("Translated Audio:")
            st.audio(tts_file, format="audio/wav")
