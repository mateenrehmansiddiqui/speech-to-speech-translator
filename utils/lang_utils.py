from langdetect import detect, DetectorFactory

DetectorFactory.seed = 0

LANGUAGE_MAP = {
    "en": "🇬🇧 English",
    "de": "🇩🇪 German",
    "fr": "🇫🇷 French",
    "es": "🇪🇸 Spanish",
    "it": "🇮🇹 Italian",
    "ru": "🇷🇺 Russian",
    "zh-cn": "🇨🇳 Chinese (Simplified)",
    "ja": "🇯🇵 Japanese",
    "ko": "🇰🇷 Korean",
    "pt": "🇵🇹 Portuguese",
    "nl": "🇳🇱 Dutch",
    "tr": "🇹🇷 Turkish",
}

NLLB_LANG_MAP = {
    "en": "eng_Latn",
    "de": "deu_Latn",
    "fr": "fra_Latn",
    "es": "spa_Latn",
    "it": "ita_Latn",
    "ru": "rus_Cyrl",
    "zh-cn": "zho_Hans",
    "ja": "jpn_Jpan",
    "ko": "kor_Hang",
    "pt": "por_Latn",
    "nl": "nld_Latn",
    "tr": "tur_Latn",
}

def detect_language(text: str):
    try:
        code = detect(text)
        lang = LANGUAGE_MAP.get(code, "Unknown")
        return code, lang
    except Exception:
        return None, "Could not detect language."
