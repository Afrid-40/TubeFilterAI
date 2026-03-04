# config.py
import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(BASE_DIR, "models")
CSV_PATH = os.path.join(DATA_DIR, "youtube_comments.csv")

# NLP Settings
SPACY_MODEL = "en_core_web_sm"
STOPWORDS = None  # Will be loaded in utils
EMOJI_SENTIMENT_DICT = {
    "😍": 1, "❤️": 1, "🔥": 1, "👍": 1, "🎉": 1, "✨": 1,
    "😢": -1, "😡": -1, "👎": -1, "💔": -1, "😭": -1,
    "😊": 1, "🙂": 0.5, "😐": 0, "😕": -0.5, "🤔": 0
}