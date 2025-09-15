from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Basic AI Agent")

class MessageIn(BaseModel):
    message: str

history = []

def triage_text(text: str):
    text = text.lower()
    if "bleeding" in text or "unconscious" in text:
        return "emergency", "🚨 Please go to the hospital immediately!"
    if "fever" in text or "dizziness" in text:
        return "urgent", "⚠️ Visit a clinic soon."
    return "mild", "✅ Rest, drink water, and monitor."

@app.post("/api/message")
def analyze(payload: MessageIn):
    level, advice = triage_text(payload.message)
    response = {"triage_level": level, "advice": advice}
    history.append({"user": payload.message, "agent": response})
    return response

@app.get("/api/history")
def get_history():
    return history
