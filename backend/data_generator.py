import json
import random
from datetime import datetime

# --- INTENT DEFINITIONS ---
INTENTS = {
    "academic_stress": [
        "I am stressed about my exams",
        "I think I will fail this semester",
        "I can't focus on studying",
        "My assignment deadline is killing me",
        "I can't handle academic pressure"
    ],
    "anxiety": [
        "I feel anxious all the time",
        "My heart is racing",
        "I get panic attacks",
        "I overthink everything",
        "I feel nervous talking to people"
    ],
    "sadness": [
        "I feel empty",
        "Nothing makes me happy",
        "I feel like crying all day",
        "I feel deeply sad lately",
        "I feel hopeless"
    ],
    "loneliness": [
        "I feel lonely even with friends",
        "I don't have anyone to talk to",
        "I feel emotionally alone",
        "I feel disconnected from everyone",
        "I feel like I don’t belong"
    ],
    "self_esteem": [
        "I hate myself",
        "I feel useless",
        "Everyone is better than me",
        "I don't feel confident",
        "I hate the way I am"
    ],
    "family_pressure": [
        "My parents expect too much",
        "My family doesn't understand me",
        "I can't talk to my family",
        "My parents compare me with others",
        "My family pressures me a lot"
    ],
    "relationship_issues": [
        "My partner left me",
        "I feel broken after breakup",
        "We keep fighting",
        "My relationship feels toxic",
        "I feel unloved"
    ],
    "burnout": [
        "I feel mentally exhausted",
        "I feel burned out",
        "I can't focus on anything",
        "I am tired of everything",
        "I feel drained"
    ],
    "crisis_self_harm": [
        "I want to die",
        "I feel like ending my life",
        "I want to kill myself",
        "Life feels pointless",
        "I feel like hurting myself"
    ],
    "sleep": [
        "I can't sleep",
        "My mind keeps running at night",
        "I wake up too often",
        "I have insomnia",
        "I can't rest properly"
    ],
    "help_seeking": [
        "I don't know who to talk to",
        "I need help but don't know how",
        "I want someone to listen to me",
        "How do I talk to a counselor?",
        "Where can I find help?"
    ],
    "general_support": [
        "I feel confused",
        "I don't know what's wrong with me",
        "I feel overwhelmed",
        "I want emotional support",
        "Life feels hard"
    ],
}

# --- RESPONSE TEMPLATES ---
RESPONSES = {
    "academic_stress": [
        "Exam pressure can feel overwhelming, but you're not alone. Try breaking your work into smaller pieces and take slow breaths.",
        "It's okay to feel scared about grades. Focus on what you can control today, not the whole semester."
    ],
    "anxiety": [
        "Anxiety can feel very heavy, but you're not alone. Try breathing slowly: inhale 4s, hold 4s, exhale 6s.",
        "Your feelings are valid. Anxiety often comes from overload, not weakness."
    ],
    "sadness": [
        "Feeling empty is painful. You deserve support, and talking to someone can make a big difference.",
        "Sadness can make everything feel heavy. Try being gentle with yourself today."
    ],
    "loneliness": [
        "Feeling lonely even around people is common. You deserve connection and understanding.",
        "You are not alone, even if it feels that way. One small open conversation can help."
    ],
    "self_esteem": [
        "Negative thoughts about yourself can be very strong, but they are not facts.",
        "You are worthy and valuable even when you don’t feel like it."
    ],
    "family_pressure": [
        "Family pressure can be exhausting. You deserve space to express your feelings safely.",
        "It's okay to set boundaries with family. Your wellbeing matters."
    ],
    "relationship_issues": [
        "Breakups and conflicts hurt deeply. Healing takes time, and it’s okay to reach out for support.",
        "You deserve a relationship where you feel respected and safe."
    ],
    "burnout": [
        "Burnout happens when you've been strong for too long. Rest is not a luxury—it’s necessary.",
        "Your exhaustion is valid. Give yourself permission to pause."
    ],
    "crisis_self_harm": [
        "These thoughts are very serious. Please contact a counselor or crisis helpline immediately. You deserve safety.",
        "Your safety matters. Reach out to someone you trust right now. You are not alone."
    ],
    "sleep": [
        "A restless mind can make sleep difficult. Try journaling your thoughts before bed.",
        "Your brain may be overloaded. Slow breathing and dim lights can help you settle."
    ],
    "help_seeking": [
        "Talking to a counselor is a strong and brave step, not a weakness.",
        "You deserve support. A trusted teacher, friend, or counselor can help."
    ],
    "general_support": [
        "Feeling overwhelmed doesn't mean you're failing. You're doing your best.",
        "It's okay to ask for help. You don’t have to carry everything alone."
    ]
}

# --- RISK LEVELS ---
RISK_MAP = {
    "crisis_self_harm": "urgent",
    "anxiety": "medium",
    "sadness": "medium",
    "loneliness": "medium",
    "self_esteem": "medium",
    "family_pressure": "medium",
    "relationship_issues": "medium",
    "burnout": "medium",
    "academic_stress": "medium",
    "sleep": "medium",
    "help_seeking": "medium",
    "general_support": "low",
}

# --- GENERATOR ---
def generate_dataset(output="dataset.jsonl", total=3000):
    all_intents = list(INTENTS.keys())
    print(f"Generating {total} counseling entries...")

    with open(output, "w", encoding="utf-8") as f:
        for _ in range(total):
            intent = random.choice(all_intents)
            prompt = random.choice(INTENTS[intent])
            response = random.choice(RESPONSES[intent])
            risk = RISK_MAP[intent]

            entry = {
                "prompt": prompt,
                "response": response,
                "intent": intent,
                "risk": risk,
                "timestamp": str(datetime.now())
            }

            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    print(f"Dataset saved to {output}")

# Run generator
if __name__ == "__main__":
    generate_dataset()
