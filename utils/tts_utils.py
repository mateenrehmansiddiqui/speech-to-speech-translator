import tempfile
from TTS.api import TTS


COQUI_MODEL_MAP = {
    "en": "tts_models/en/ljspeech/tacotron2-DDC",
    "de": "tts_models/de/thorsten/tacotron2-DDC",
    "fr": "tts_models/fr/css10/vits",
    "es": "tts_models/es/mai/tacotron2-DDC",
    "it": "tts_models/it/mai_female/glow-tts",
}

FALLBACK_MODEL = "tts_models/multilingual/multi-dataset/xtts_v2"

def load_tts_model(language):
    model_name = COQUI_MODEL_MAP.get(language, FALLBACK_MODEL)
    return TTS(model_name=model_name)

def synthesize_speech(tts, text):
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tts_file:
        if hasattr(tts, "speakers") and tts.speakers:
            tts.tts_to_file(text=text, file_path=tts_file.name, speaker=tts.speakers[0])
        else:
            tts.tts_to_file(text=text, file_path=tts_file.name)
        return tts_file.name
