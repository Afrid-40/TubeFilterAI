# preprocess.py
import re
import emoji
from utils import get_stopwords, extract_emojis   # <-- THIS LINE WAS MISSING

def clean_text(text):
    """Clean and preprocess a single comment."""
    if not isinstance(text, str):
        return ""
    
    # Lowercase
    text = text.lower()
    
    # Replace URLs
    text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', 'url', text)
    
    # Replace user mentions
    text = re.sub(r'@[^\s]+', 'user', text)
    
    # Replace multiple spaces
    text = re.sub(r'\s+', ' ', text)
    
    # Demojize (convert emoji to text)
    text = emoji.demojize(text, delimiters=(" ", " "))
    
    # Remove special chars except emojis (already demojized)
    text = re.sub(r'[^a-zA-Z0-9\s:]', ' ', text)
    
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def remove_stopwords(tokens):
    """Remove stopwords from token list."""
    stop_words = get_stopwords()
    return [word for word in tokens if word not in stop_words and len(word) > 1]

def preprocess_comment(comment):
    """Full preprocessing pipeline."""
    cleaned = clean_text(comment)
    tokens = cleaned.split()
    filtered = remove_stopwords(tokens)
    return " ".join(filtered), extract_emojis(comment)