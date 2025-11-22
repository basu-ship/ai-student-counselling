# backend/fallback_ai.py
import requests

HF_MODEL_URL = "https://api-inference.huggingface.co/models/google/flan-t5-base"

HEADERS = {
    "Content-Type": "application/json"
}

def hf_fallback_generate(prompt: str) -> str:
    """
    Free HuggingFace API fallback. No API key required.
    Uses FLAN-T5 to generate natural-language response.
    """
    try:
        payload = {"inputs": f"Provide a helpful counselling-style answer:\n{prompt}"}
        res = requests.post(HF_MODEL_URL, headers=HEADERS, json=payload, timeout=20)

        if res.status_code != 200:
            return "I'm here for you. It seems I couldn't generate a full response, but I'm listening."

        data = res.json()

        if isinstance(data, list) and len(data) > 0 and "generated_text" in data[0]:
            return data[0]["generated_text"]

        return "Thanks for sharing. I'm here with you."
    except:
        return "I'm here for you. It seems I couldn't generate a response right now."
