# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from stress_detector import analyze_text
from response_generator import generate_response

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

    # 1) Stress analysis
    stress = analyze_text(text)

    # 2) AI response generation
    ai = generate_response(text, stress)

    # 3) Fallback REMOVED (Render cannot run LLM models)

    return {
        "response_text": ai.get("response_text", "Sorry, I could not respond."),
        "sections": ai.get("sections", {}),
        "stress": stress,
    }
