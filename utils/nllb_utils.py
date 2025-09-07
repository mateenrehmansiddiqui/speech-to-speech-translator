import streamlit as st
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


@st.cache_resource
def load_nllb_model():
    model_name = "facebook/nllb-200-distilled-600M"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    return tokenizer, model

def translate_text(text, source_code, target_code, tokenizer, model):
    from utils.lang_utils import NLLB_LANG_MAP
    inputs = tokenizer(text, return_tensors="pt")
    translated_tokens = model.generate(
        **inputs,
        forced_bos_token_id=tokenizer.convert_tokens_to_ids(NLLB_LANG_MAP[target_code])
    )
    return tokenizer.decode(translated_tokens[0], skip_special_tokens=True)
