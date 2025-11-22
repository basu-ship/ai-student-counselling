# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any

from stress_detector import analyze_text
from response_generator import generate_response
from fallback_ai import hf_fallback_generate   # NEW IMPORT

app = FastAPI(title="AI Counselling Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextRequest(BaseModel):
    text: str

@app.get("/")
def health():
    return {"status": "Backend running"}

@app.post("/analyze")
def analyze(req: TextRequest):
    text = req.text.strip()

    # 1) Stress analysis (sentiment + emotions + categories)
    stress = analyze_text(text)

    # 2) Generate counselling-style response
    ai = generate_response(text, stress)

    # 3) IF Knowledge-base + templates FAIL → use fallback LLM
    if ai.get("response_text") is None or len(ai["response_text"]) < 25:
        fallback = hf_fallback_generate(text)
        ai["response_text"] = fallback
        ai["sections"]["summary"] = "Here's an AI-generated response to help you:"
        ai["sections"]["causes"] = "The AI has generated a general explanation."
        ai["sections"]["actions"] = []
        ai["sections"]["when_to_seek_help"] = "If this doesn't help, consider talking to a counselor."
        ai["sections"]["intent"] = "general_fallback"

    return {
        "response_text": ai["response_text"],
        "sections": ai["sections"],
        "stress": stress,
    }
