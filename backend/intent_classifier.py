# backend/intent_classifier.py
import re
from typing import Dict, Any, Tuple

# NOTE: keep this file dependency-free (stdlib only) so it runs everywhere.

# strong urgent / self-harm phrases (high priority)
URGENT_PATTERNS = [
    r"\bkill myself\b", r"\bi will kill myself\b", r"\bi'm going to kill myself\b",
    r"\bi am going to kill myself\b", r"\bi want to die\b", r"\bi'm going to die\b",
    r"\bi'm going to end my life\b", r"\bi want to end my life\b",
    r"\bi will end my life\b", r"\bi'm going to commit suicide\b",
    r"\bi will commit suicide\b", r"\bcommit suicide\b", r"\bready to die\b",
    r"\bi can't go on\b", r"\bi can't go on anymore\b", r"\bno reason to live\b",
]

# violent / threat patterns (others)
THREAT_PATTERNS = [
    r"\bkill someone\b", r"\bi will kill\b", r"\bi'm going to kill\b", r"\bshoot\b",
    r"\bstab\b", r"\bhurt someone\b", r"\battack\b",
]

# grief / bereavement cues
GRIEF_PATTERNS = [
    r"\bdied\b", r"\bdead\b", r"\bpassed away\b", r"\blost (my|our|a) (mother|father|mom|dad|friend|brother|sister|partner)\b",
]

# financial / legal / housing stress cues
FINANCE_PATTERNS = [
    r"\bloan\b", r"\bdebt\b", r"\bno money\b", r"\bcan't pay\b", r"\bcant pay\b", r"\brent\b",
    r"\bfinancial\b", r"\bunemployed\b", r"\blaid off\b"
]

# categories keywords (non-exhaustive, add to your needs)
INTENT_KEYWORDS = {
    "academic_stress": ["exam", "test", "assignment", "deadline", "grade", "marks", "syllabus", "study", "results"],
    "anxiety": ["anxious", "anxiety", "panic", "nervous", "worry", "sweat"],
    "sadness": ["sad", "depressed", "hopeless", "empty", "tear", "cry"],
    "burnout": ["tired", "burnout", "exhausted", "no energy", "can't focus", "can't concentrate"],
    "relationship_issues": ["breakup", "cheat", "left me", "relationship", "fight", "argue", "abuse"],
    "family_pressure": ["parents", "family", "pressure", "expectations"],
    "loneliness": ["lonely", "alone", "no friends"],
    "self_esteem": ["worthless", "useless", "hate myself", "not good enough"],
    "help_seeking": ["help", "who to talk", "talk to", "advisor", "counselor", "counsellor"],
    "finance": ["debt", "loan", "no money", "can't pay", "rent"],
    "grief": ["died", "dead", "passed away", "lost my", "funeral"],
    "threat": [],  # handled by patterns
    "crisis_self_harm": [],  # handled by urgent patterns
    "general": ["how", "what", "when", "where", "why", "tell", "explain"],
}

DEFAULT_INTENT = "general"


def _match_any(patterns, text: str) -> bool:
    for p in patterns:
        if re.search(p, text, flags=re.IGNORECASE):
            return True
    return False


def detect_intent(text: str) -> Dict[str, Any]:
    """
    Returns a dict: {"intent": str, "confidence": float, "matched": <debug>}
    Rules:
      - urgent/self-harm patterns -> crisis_self_harm (highest priority)
      - threat patterns -> threat (high priority)
      - grief/finance patterns -> grief/finance
      - keyword scoring across INTENT_KEYWORDS for other intents
      - fallback to 'help_seeking' if user asks for help; else 'general'
    """
    if not text or not text.strip():
        return {"intent": DEFAULT_INTENT, "confidence": 1.0, "matched": []}

    t = text.strip().lower()
    matched = []

    # 1) urgent self-harm
    if _match_any(URGENT_PATTERNS, t):
        return {"intent": "crisis_self_harm", "confidence": 0.99, "matched": ["urgent_pattern"]}

    # 2) explicit threat of harm to others
    if _match_any(THREAT_PATTERNS, t):
        return {"intent": "threat", "confidence": 0.95, "matched": ["threat_pattern"]}

    # 3) grief
    if _match_any(GRIEF_PATTERNS, t):
        return {"intent": "grief", "confidence": 0.9, "matched": ["grief_pattern"]}

    # 4) finance
    if _match_any(FINANCE_PATTERNS, t):
        return {"intent": "finance", "confidence": 0.9, "matched": ["finance_pattern"]}

    # 5) keyword scoring for other intents
    scores = {}
    words = re.findall(r"[a-zA-Z0-9']+", t)
    for intent, kws in INTENT_KEYWORDS.items():
        s = 0
        for kw in kws:
            if kw in t:
                s += 2
        for w in words:
            for kw in kws:
                if w == kw or kw in w:
                    s += 0.5
        scores[intent] = s

    # pick highest scoring intent
    best_intent = DEFAULT_INTENT
    best_score = 0.0
    for k, v in scores.items():
        if v > best_score:
            best_score = v
            best_intent = k

    # help-seeking explicit check
    if "help" in t or "talk to" in t or "who to talk" in t or "counsel" in t:
        # boost help_seeking
        if best_intent == "general":
            best_intent = "help_seeking"
            best_score = max(best_score, 1.0)

    # confidence heuristic: normalize by an ad-hoc scale
    total = sum(scores.values()) + 1e-9
    confidence = round(min(0.98, max(0.2, best_score / (total + 1e-6))), 3) if total > 0 else 0.5

    # If no real hits, fallback to general/help_seeking
    if best_score == 0:
        fallback = "help_seeking" if ("help" in t or "counsel" in t or "talk" in t) else "general"
        return {"intent": fallback, "confidence": 0.5, "matched": []}

    return {"intent": best_intent, "confidence": confidence, "matched": []}
