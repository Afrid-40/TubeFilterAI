# utils.py
import nltk
from nltk.corpus import stopwords
import emoji
import re
from config import STOPWORDS, EMOJI_SENTIMENT_DICT

# Download required NLTK data
def download_nltk_data():
    nltk.download('stopwords', quiet=True)
    nltk.download('punkt', quiet=True)

# Load stopwords once
def get_stopwords():
    global STOPWORDS
    if STOPWORDS is None:
        download_nltk_data()
        STOPWORDS = set(stopwords.words('english'))
    return STOPWORDS

# Extract emojis
def extract_emojis(text):
    return [char for char in text if char in emoji.EMOJI_DATA]

# Emoji sentiment score
def emoji_sentiment_score(emojis):
    if not emojis:
        return 0
    return sum(EMOJI_SENTIMENT_DICT.get(e, 0) for e in emojis) / len(emojis)