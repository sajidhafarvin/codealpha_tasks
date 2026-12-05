import io
import time
import requests
import streamlit as st
from deep_translator import GoogleTranslator
from deep_translator.exceptions import TooManyRequests
from gtts import gTTS

LANGS = GoogleTranslator().get_supported_languages(as_dict=True)  # {'tamil': 'ta', ...}
names = sorted(LANGS.keys())


def mymemory_translate(text, src_code, tgt_code):
    if len(text) > 500:
        raise ValueError("Backup service-ku max 500 characters. Text-a konjam kuraiyunga.")
    pair = f"{'Autodetect' if src_code == 'auto' else src_code}|{tgt_code}"
    r = requests.get(
        "https://api.mymemory.translated.net/get",
        params={"q": text, "langpair": pair},
        timeout=15,
    )
    r.raise_for_status()
    data = r.json()
    if str(data.get("responseStatus")) != "200":
        raise RuntimeError(data.get("responseDetails", "MyMemory error"))
    return data["responseData"]["translatedText"]


def do_translate(text, src, tgt):
    src_code = "auto" if src == "auto" else LANGS[src]
    tgt_code = LANGS[tgt]
    # Google block aana 10 minutes Google-a skip pannum
    if time.time() > st.session_state.get("skip_google_until", 0):
        try:
            return GoogleTranslator(source=src_code, target=tgt_code).translate(text), "Google"
        except TooManyRequests:
            st.session_state["skip_google_until"] = time.time() + 600
    return mymemory_translate(text, src_code, tgt_code), "MyMemory"


st.title("🌐 Language Translation Tool")
c1, c2 = st.columns(2)
src = c1.selectbox("From", ["auto"] + names)
tgt = c2.selectbox("To", names, index=names.index("tamil"))
text = st.text_area("Enter text", height=150)

if st.button("Translate") and text.strip():
    try:
        result, engine = do_translate(text, src, tgt)
        st.session_state["result"] = result
        st.session_state["engine"] = engine
        st.session_state["tgt_code"] = LANGS[tgt]
    except Exception as e:
        st.error(f"Translation failed: {e}")

if "result" in st.session_state:
    st.subheader("Translation")
    st.code(st.session_state["result"], language=None)  # hover pannaa copy button varum
    st.caption(f"Translated using {st.session_state['engine']}")
    if st.button("🔊 Speak"):
        try:
            buf = io.BytesIO()
            gTTS(st.session_state["result"], lang=st.session_state["tgt_code"]).write_to_fp(buf)
            st.audio(buf.getvalue(), format="audio/mp3")
        except Exception:
            st.warning("Indha language-ku speech support illa.")