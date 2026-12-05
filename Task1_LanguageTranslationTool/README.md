# CodeAlpha Language Translation Tool

A web app to translate text between languages, built with Python and Streamlit.

## Features
- Select source and target languages (with auto-detect)
- Google Translate (via deep-translator) with automatic MyMemory API fallback
- Copy button for the translated text
- Text-to-speech for the translation (gTTS)

## Tech Stack
Python, Streamlit, deep-translator, MyMemory API, gTTS

## How to run
pip install -r requirements.txt
streamlit run app.py