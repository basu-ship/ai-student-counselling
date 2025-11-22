import re
import json
from pathlib import Path
from typing import Any, Dict, List

# try to import transformers; if not available, fallback to TextBlob
try:
    from transformers import pipeline
    _HAS_TRANSFORMERS = True
except Exception:
    _HAS_TRANSFORMERS = False

try:
    from textblob import TextBlob
    _HAS_TEXTBLOB = True
except Exception:
    _HAS_TEXTBLOB = False

BASE_DIR = Path(__file__).parent
SUGGESTIONS = json.load(open(BASE_DIR / "suggestions.json", "r", encoding="utf-8"))

KEYWORD_CATEGORIES = {
    "Academic Stress": [
        "exam", "test", "assignment", "deadline", "marks", "grades",
        "project", "presentation", "failing", "fail", "results", "score"
    ],
    "Anxiety": [
        "anxious", "anxiety", "panic", "nervous", "worry",
        "pressure", "overwhelmed", "can't handle"
    ],
    "Sadness": [
        "sad", "depressed", "hopeless", "cry", "tears", "empty"
    ],
    "Burnout": [
        "tired", "exhausted", "burnout", "sleep", "fatigue"
    ],
    "Relationship": ["relationship", "breakup", "partner", "girlfriend", "boyfriend"],
    "Family": ["parents", "family", "home", "pressure"],
    "Loneliness": ["lonely", "alone"],
    "Self-esteem": ["useless", "worthless", "hate myself"]
}

# Crisis phrases
CRISIS_PATTERNS = r"(kill myself|suicid|end my life|want to die|no reason to live)"

SENTIMENT_MODEL = "distilbert-base-uncased-finetuned-sst-2-english"
EMOTION_MODEL = "j-hartmann/emotion-english-distilbert-base"

_sentiment_pipe = None
_emotion_pipe = None


def init_models():
    global _sentiment_pipe, _emotion_pipe
    if not _HAS_TRANSFORMERS:
        return
    try:
        if _sentiment_pipe is None:
            _sentiment_pipe = pipeline("sentiment-analysis", model=SENTIMENT_MODEL)
        if _emotion_pipe is None:
            _emotion_pipe = pipeline("text-classification", model=EMOTION_MODEL, return_all_scores=True)
    except:
        pass


def extract_categories(text: str) -> List[str]:
    text_l = text.lower()
    found = []
    for cat, kws in KEYWORD_CATEGORIES.items():
        for kw in kws:
            if kw in text_l:
                found.append(cat)
                break
    return found


def detect_sentiment(text: str) -> Dict[str, Any]:
    init_models()

    sentiment = {"label": "NEUTRAL", "score": 0.0}
    emotions = []

    if _HAS_TRANSFORMERS and _sentiment_pipe:
        try:
            s = _sentiment_pipe(text, truncation=True)[0]
            sentiment = {"label": s["label"], "score": float(s["score"])}
        except:
            pass
    elif _HAS_TEXTBLOB:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        sentiment = {
            "label": "POSITIVE" if polarity > 0.1 else "NEGATIVE" if polarity < -0.1 else "NEUTRAL",
            "score": abs(float(polarity)),
        }

    return {"sentiment": sentiment, "emotions": emotions}


def compute_stress_score(sentiment, categories, text):
    score = 0.0

    # negative sentiment
    if sentiment["label"] == "NEGATIVE":
        score += 0.5 * sentiment["score"]

    # category boosts
    if "Academic Stress" in categories:
        score += 0.25
    if "Sadness" in categories:
        score += 0.35
    if "Anxiety" in categories:
        score += 0.25

    # "hopeless" or "failing" escalation
    if "hopeless" in text.lower() or "failing" in text.lower():
        score += 0.4

    # crisis
    if re.search(CRISIS_PATTERNS, text.lower()):
        return 0.98

    return round(max(0, min(1, score)), 3)


def map_score(score):
    if score >= 0.85:
        return {"stress_level": "Urgent", "risk": "urgent"}
    if score >= 0.6:
        return {"stress_level": "High", "risk": "high"}
    if score >= 0.35:
        return {"stress_level": "Medium", "risk": "medium"}
    return {"stress_level": "Low", "risk": "low"}


def pick_suggestions(categories, risk):
    if risk == "urgent":
        return SUGGESTIONS["Crisis"] + SUGGESTIONS["General"]

    out = []
    for c in categories:
        out.extend(SUGGESTIONS.get(c, []))

    if not out:
        out = SUGGESTIONS["General"]

    return list(dict.fromkeys(out))[:6]


def analyze_text(text: str) -> Dict[str, Any]:
    text = text.strip()
    if not text:
        return {"error": "Empty input"}

    categories = extract_categories(text)
    se = detect_sentiment(text)
    sentiment = se["sentiment"]

    score = compute_stress_score(sentiment, categories, text)
    mapped = map_score(score)

    suggestions = pick_suggestions(categories, mapped["risk"])

    return {
        "score": score,
        "stress_level": mapped["stress_level"],
        "risk": mapped["risk"],
        "sentiment": sentiment,
        "categories": categories or ["General"],
        "top_emotions": [],
        "suggestions": suggestions,
    }
