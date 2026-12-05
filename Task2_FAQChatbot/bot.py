import json
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

for pkg in ["punkt", "punkt_tab", "stopwords", "wordnet"]:
    nltk.download(pkg, quiet=True)

lemmatizer = WordNetLemmatizer()
stop = set(stopwords.words("english"))


def preprocess(text):
    tokens = word_tokenize(text.lower())
    return " ".join(
        lemmatizer.lemmatize(t) for t in tokens
        if t not in string.punctuation and t not in stop
    )


class FAQBot:
    def __init__(self, path="faqs.json", threshold=0.3):
        with open(path, encoding="utf-8") as f:
            self.faqs = json.load(f)
        self.threshold = threshold
        self.vectorizer = TfidfVectorizer()
        self.matrix = self.vectorizer.fit_transform(
            [preprocess(q["question"] + " " + q.get("keywords", "")) for q in self.faqs]
        )

    def answer(self, user_q):
        vec = self.vectorizer.transform([preprocess(user_q)])
        sims = cosine_similarity(vec, self.matrix)[0]
        best = sims.argmax()
        if sims[best] < self.threshold:
            return "Sorry, I didn't understand. Can you rephrase your question?", float(sims[best])
        return self.faqs[best]["answer"], float(sims[best])