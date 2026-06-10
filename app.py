from deep_translator import GoogleTranslator
import streamlit as st

LANGUAGES = {
    "English": "en", "Hindi": "hi", "French": "fr",
    "Spanish": "es", "German": "de", "Chinese": "zh-CN",
    "Japanese": "ja", "Arabic": "ar", "Russian": "ru",
    "Gujarati": "gu", "Marathi": "mr", "Tamil": "ta"
}

st.set_page_config(page_title="AI Translator App", page_icon="🌐")

st.title("🌐 AI Translator App")
st.markdown("**Translate text between 12 languages instantly!**")

col1, col2 = st.columns(2)
with col1:
    src_lang = st.selectbox("From:", list(LANGUAGES.keys()))
with col2:
    tgt_lang = st.selectbox("To:", list(LANGUAGES.keys()), index=1)

input_text = st.text_area("Enter Text:", height=150)

if st.button("🌐 Translate"):
    if input_text.strip():
        with st.spinner("Translating..."):
            result = GoogleTranslator(
                source=LANGUAGES[src_lang],
                target=LANGUAGES[tgt_lang]
            ).translate(input_text)
        st.success("Translation:")
        st.write(result)
    else:
        st.warning("Please enter text to translate!")