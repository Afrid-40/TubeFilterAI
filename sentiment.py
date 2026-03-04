# sentiment.py
import spacy
from textblob import TextBlob
from utils import emoji_sentiment_score
from preprocess import preprocess_comment

# Load spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("spaCy model not found. Run: python -m spacy download en_core_web_sm")
    raise

def rule_based_sentiment(text):
    """Simple rule-based sentiment using keywords."""
    positive_words = {'love', 'great', 'amazing', 'best', 'excellent', 'awesome', 'good', 'nice', 'helpful', 'perfect', 'brilliant'}
    negative_words = {'hate', 'bad', 'worst', 'boring', 'annoying', 'terrible', 'garbage', 'dislike', 'confusing', 'waste'}
    
    words = set(text.lower().split())
    pos_count = len(words & positive_words)
    neg_count = len(words & negative_words)
    
    if pos_count > neg_count:
        return "Positive"
    elif neg_count > pos_count:
        return "Negative"
    else:
        return "Neutral"

def analyze_sentiment(comment):
    """Analyze sentiment using hybrid approach: TextBlob + Emoji + Rules."""
    processed_text, emojis = preprocess_comment(comment)
    
    # TextBlob polarity
    blob = TextBlob(processed_text)
    polarity = blob.sentiment.polarity  # -1 to 1
    
    # Emoji boost
    emoji_boost = emoji_sentiment_score(emojis) * 0.3  # weighted
    
    # Final score
    final_score = polarity + emoji_boost
    
    # Rule-based fallback
    rule_label = rule_based_sentiment(comment)
    
    # Combine
    if final_score > 0.1:
        label = "Positive"
    elif final_score < -0.1:
        label = "Negative"
    else:
        label = "Neutral"
    
    # If rule strongly disagrees, adjust
    if rule_label != "Neutral" and rule_label != label:
        confidence = abs(final_score)
        if confidence < 0.5:
            label = rule_label  # trust rules on low confidence
    
    return {
        "original": comment,
        "cleaned": processed_text,
        "emojis": emojis,
        "polarity": round(polarity, 3),
        "emoji_boost": round(emoji_boost, 3),
        "final_score": round(final_score, 3),
        "label": label
    }