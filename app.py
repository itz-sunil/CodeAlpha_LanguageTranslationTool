
import streamlit as st
from deep_translator import GoogleTranslator
from deep_translator.exceptions import TranslationNotFound

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍"
)

st.title("🌍 Language Translation Tool")
st.write("Translate text from one language to another easily.")

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Korean": "ko"
}

source_language = st.selectbox(
    "Select Source Language",
    list(languages.keys())
)

target_language = st.selectbox(
    "Select Target Language",
    list(languages.keys()),
    index=1
)

text = st.text_area("Enter text to translate:")

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")
    elif source_language == target_language:
        st.warning("Please select two different languages.")
    else:
        try:
            translator = GoogleTranslator(
                source=languages[source_language],
                target=languages[target_language]
            )
            result = translator.translate(text)

            st.success("Translation completed!")
            st.text_area("Translated Text:", result, height=150)

        except Exception as error:
            st.error(f"Translation failed: {error}")
