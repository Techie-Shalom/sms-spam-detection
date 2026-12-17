

import streamlit as st
import re
import string
import nltk
import joblib

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

# Page configuration
st.set_page_config(
    page_title="SMS Spam Detector",
    page_icon="📩",
    layout="centered"
)

# Load model and vectorizer
model = joblib.load("data/spam_model.pkl")
tfidf = joblib.load("data/tfidf_vectorizer.pkl")

# Initialize text-processing tools
nltk.download('stopwords', quiet=True)
nltk.download('punkt_tab', quiet=True)
stop_words = set(stopwords.words('english'))
stemmer = PorterStemmer()

# Text preprocessing
def preprocess_message(message):
    message = message.lower()
    message = re.sub(r'http\S+|www\S+', '', message)
    message = re.sub(r'<.*?>', '', message)
    message = message.translate(
        str.maketrans('', '', string.punctuation)
    )
    message = re.sub(r'\d+', '', message)
    message = re.sub(r'\s+', ' ', message).strip()

    tokens = word_tokenize(message)
    tokens = [word for word in tokens if word not in stop_words]
    tokens = [stemmer.stem(word) for word in tokens]

    return ' '.join(tokens)

# Application interface
st.title("📩 Intelligent SMS Spam Detector")

st.write(
    "Enter a text message below to determine "
    "whether it is legitimate or spam."
)

message = st.text_area(
    "Enter your SMS message:",
    placeholder="Type your message here...",
    key="sms_input"
)

if st.button("Check Message", key="check_sms_button"):

    if message.strip():
        processed = preprocess_message(message)
        message_vector = tfidf.transform([processed])
        prediction = model.predict(message_vector)[0]

        if prediction == "spam":
            st.error("⚠️ This message is classified as SPAM.")
        else:
            st.success(
                "✅ This message is classified as HAM (Legitimate)."
            )
    else:
        st.warning("Please enter a message first.")

st.divider()

st.caption("SMS Spam Detection System | Machine Learning Project")
