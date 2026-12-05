# CodeAlpha FAQ Chatbot

A chatbot that answers frequently asked questions using NLP.

## How it works
1. FAQs are stored in `faqs.json`
2. Text is preprocessed with NLTK (tokenize, lowercase, remove stopwords, lemmatize)
3. The user's question is matched to the closest FAQ using TF-IDF and cosine similarity
4. The best answer is shown in a Streamlit chat UI

## Tech Stack
Python, NLTK, scikit-learn, Streamlit

## How to run
pip install -r requirements.txt
streamlit run app.py

## Limitations
TF-IDF matches words, not meaning, so synonyms are handled through a `keywords` field in `faqs.json`.