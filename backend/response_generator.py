from typing import Dict, Any, List, Optional
from pathlib import Path
import json
import random

BASE_DIR = Path(__file__).parent

# Load knowledge base
try:
    with open(BASE_DIR / "knowledge_base.json", "r", encoding="utf-8") as f:
        KNOWLEDGE_BASE = json.load(f)
except:
    KNOWLEDGE_BASE = []


# ---------------------------------------------------------
# 1. FRIENDLY OPENERS
# ---------------------------------------------------------

OPENERS = {
    "Low": [
        "I appreciate that you shared this with me.",
        "Thanks for opening up — I’m here with you.",
        "You did the right thing by telling me.",
        "Thanks for being honest with me."
    ],
    "Medium": [
        "I can sense this has been difficult for you.",
        "It sounds like you're under some pressure.",
        "What you're feeling is valid — and I'm here with you.",
        "That seems genuinely tough to handle alone."
    ],
    "High": [
        "It sounds like you’re really struggling right now.",
        "I can feel the weight in what you shared — this is serious.",
        "You seem overwhelmed, and that matters.",
        "What you're going through deserves real support."
    ],
    "Urgent": [
        "This sounds extremely serious, and your safety matters most.",
        "You're in a very intense place right now.",
        "It sounds like a crisis situation.",
        "You shouldn’t face this alone — this is urgent."
    ]
}


# ---------------------------------------------------------
# 2. SUMMARIES (Mood-Based Variations)
# ---------------------------------------------------------

SUMMARY = {
    "Low": [
        "You seem to be in a stable state, but your feelings still matter.",
        "It doesn’t sound highly distressing, but it's still important.",
        "You're managing, but it’s okay to talk about how you feel.",
        "Things seem manageable, and I’m here to support you."
    ],
    "Medium": [
        "It seems like you're going through something challenging.",
        "You sound emotionally strained.",
        "It looks like you're dealing with some pressure.",
        "You're carrying something heavy right now."
    ],
    "High": [
        "You appear to be in real distress.",
        "Things seem overwhelming for you right now.",
        "You’re dealing with strong emotional pressure.",
        "This sounds very difficult and heavy."
    ],
    "Urgent": [
        "This feels like a crisis situation.",
        "Your safety is the top priority right now.",
        "This sounds extremely serious and immediate.",
        "You shouldn’t handle this alone."
    ]
}


# ---------------------------------------------------------
# 3. ACTIONS (Different Sets)
# ---------------------------------------------------------

ACTION_SETS = {
    "Low": [
        "Take a short walk or change your environment for a moment.",
        "Drink a glass of water and take a few calm breaths.",
        "Write down your thoughts for 3–5 minutes.",
        "Relax your shoulders slowly — tension builds up there."
    ],
    "Medium": [
        "Talk to someone you trust about how you're feeling.",
        "Step outside for some fresh air if possible.",
        "Break your worries into smaller, manageable steps.",
        "Try grounding yourself by noticing 5 things around you."
    ],
    "High": [
        "Reach out to a close friend or family member right now.",
        "Pause and take slow breaths — inhale 4, hold 3, exhale 6.",
        "Avoid handling this alone — connection helps.",
        "If possible, take a short break from what’s overwhelming you."
    ],
    "Urgent": [
        "Please don’t stay alone — stay near someone you trust.",
        "Contact a counselor or emergency service immediately.",
        "Tell someone nearby how you're feeling right now.",
        "Reach out to a trusted adult or helpline immediately."
    ]
}


# ---------------------------------------------------------
# 4. HELP TEXT
# ---------------------------------------------------------

COUNSELLOR = "+91-XXXXXXXXXX"

HELP_TEXT = {
    "Low": [
        "If things get worse, reaching out to a counselor could help.",
        "You can talk to a trusted adult if you need clarity or support."
    ],
    "Medium": [
        "Consider speaking with a counselor if these feelings continue.",
        "You don’t have to manage this alone — reaching out could help."
    ],
    "High": [
        f"It may really help to speak with a counselor soon: {COUNSELLOR}",
        "Please reach out to someone supportive — you deserve help."
    ],
    "Urgent": [
        f"This is an emergency — please contact a counselor or emergency services immediately: {COUNSELLOR}",
        "Your safety matters most — get immediate help from someone nearby."
    ]
}


# ---------------------------------------------------------
# 5. INTENT MAPPING
# ---------------------------------------------------------

def detect_intent(user_text: str, analysis: Dict[str, Any]) -> str:
    risk = analysis.get("risk", "low")
    categories = analysis.get("categories", [])
    text = user_text.lower()

    if risk == "urgent":
        return "crisis_self_harm"
    if "Academic Stress" in categories:
        return "academic_stress"
    if "Sadness" in categories:
        return "sadness"
    if "Anxiety" in categories:
        return "anxiety"
    if "Self-esteem" in categories:
        return "self_esteem"

    return "general"


# ---------------------------------------------------------
# 6. Optional KB Response
# ---------------------------------------------------------

def choose_kb(intent: str, risk: str) -> Optional[str]:
    if not KNOWLEDGE_BASE:
        return None

    matches = [x for x in KNOWLEDGE_BASE if x["intent"] == intent]

    if risk == "urgent":
        urgent = [x for x in matches if x["risk"] == "urgent"]
        if urgent:
            matches = urgent

    return random.choice(matches)["response"] if matches else None


# ---------------------------------------------------------
# 7. MAIN RESPONSE
# ---------------------------------------------------------

def generate_response(user_text: str, analysis: Dict[str, Any]) -> Dict[str, Any]:
    mood = analysis.get("stress_level", "Low")
    risk = analysis.get("risk", "low")
    suggestions = analysis.get("suggestions", [])

    intent = detect_intent(user_text, analysis)
    kb = choose_kb(intent, risk)

    opener = random.choice(OPENERS[mood])
    summary = random.choice(SUMMARY[mood])
    actions = random.sample(ACTION_SETS[mood], k=min(3, len(ACTION_SETS[mood])))
    help_text = random.choice(HELP_TEXT[mood])

    # Merge suggestions
    for s in suggestions:
        if s not in actions and len(actions) < 6:
            actions.append(s)

    lines = [opener]

    if kb:
        lines.append(kb)
    else:
        lines.append(summary)

    lines.append("Here are a few things you may try:\n- " + "\n- ".join(actions))
    lines.append(help_text)

    return {
        "response_text": "\n\n".join(lines),
        "sections": {
            "summary": summary,
            "actions": actions,
            "when_to_seek_help": help_text,
            "intent": intent
        }
    }
