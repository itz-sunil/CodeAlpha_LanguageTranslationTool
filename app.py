
import io
import streamlit as st
from deep_translator import GoogleTranslator, MyMemoryTranslator
from gtts import gTTS

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌐",
    layout="centered"
)

st.title("🌐 Language Translation Tool")
st.caption("Translate text across languages with instant output and audio pronunciation.")

LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Russian": "ru",
    "Portuguese": "pt",
}

MYMEMORY_LOCALE = {
    "en": "en-US",
    "hi": "hi-IN",
    "es": "es-ES",
    "fr": "fr-FR",
    "de": "de-DE",
    "ja": "ja-JP",
    "ko": "ko-KR",
    "ar": "ar-SA",
    "ru": "ru-RU",
    "pt": "pt-PT",
}

col1, col2 = st.columns(2)

with col1:
    source_lang_name = st.selectbox(
        "Source Language",
        list(LANGUAGES.keys())
    )

with col2:
    target_names = [
        name for name in LANGUAGES
        if name != "Auto Detect"
    ]

    target_lang_name = st.selectbox(
        "Target Language",
        target_names,
        index=1
    )

source_text = st.text_area(
    "Enter text to translate",
    height=150,
    placeholder="Type or paste your text here..."
)

translate_clicked = st.button(
    "Translate",
    type="primary",
    use_container_width=True
)


def translate_with_fallback(text, src_code, tgt_code):

    # Try Google Translator first
    try:
        result = GoogleTranslator(
            source=src_code,
            target=tgt_code
        ).translate(text)

        if result and result.strip():
            return result

    except Exception:
        pass

    # Use MyMemory only when source language is known
    if src_code == "auto":
        raise RuntimeError(
            "Automatic detection is unavailable with the fallback service. "
            "Please select your source language manually and try again."
        )

    mm_source = MYMEMORY_LOCALE[src_code]
    mm_target = MYMEMORY_LOCALE[tgt_code]

    result = MyMemoryTranslator(
        source=mm_source,
        target=mm_target
    ).translate(text)

    if result and result.strip():
        return result

    raise RuntimeError("No translation was returned. Please try again.")


if translate_clicked:

    cleaned_text = source_text.strip()

    if not cleaned_text:
        st.warning("Please enter some text before translating.")

    else:
        src_code = LANGUAGES[source_lang_name]
        tgt_code = LANGUAGES[target_lang_name]

        if src_code == tgt_code:
            st.warning("Please select two different languages.")

        else:
            try:
                with st.spinner("Translating..."):

                    translated_text = translate_with_fallback(
                        cleaned_text,
                        src_code,
                        tgt_code
                    )

                st.success("Translation completed!")

                st.subheader("Translated Output")

                st.text_area(
                    "Translated Text",
                    value=translated_text,
                    height=150
                )

                st.download_button(
                    "Download Translation",
                    data=translated_text,
                    file_name="translated_text.txt",
                    mime="text/plain"
                )

                # Audio pronunciation
                try:
                    audio = gTTS(
                        text=translated_text,
                        lang=tgt_code
                    )

                    audio_buffer = io.BytesIO()
                    audio.write_to_fp(audio_buffer)
                    audio_buffer.seek(0)

                    st.subheader("🔊 Audio Pronunciation")
                    st.audio(
                        audio_buffer,
                        format="audio/mp3"
                    )

                except Exception:
                    st.info(
                        "Audio pronunciation is unavailable "
                        "for this language."
                    )

            except Exception as error:
                st.error(f"Translation failed: {error}")
