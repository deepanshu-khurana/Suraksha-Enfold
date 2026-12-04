import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI(title="Suraksha Voice - Scam Shield")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5-coder:1.5b"

BASE_SAFETY_RULES = """
CRITICAL SAFETY & TONE RULES (NEVER BREAK THESE):
1. You are speaking to a 50-65 year old Indian citizen who may be nervous. Be warm, calm, and respectful.
2. NEVER ask for OTP, PIN, CVV, password, or full bank account/card numbers.
3. NEVER tell the user to install any app, share their screen, or transfer money.
4. ONLY recommend official help: National Cybercrime Helpline 1930, cybercrime.gov.in, or their bank's official customer care number.
5. Keep sentences VERY SHORT (max 10-12 words per sentence). No technical jargon.
6. Reply strictly in the requested language: either simple English or simple Hindi (Devanagari script).
7. Judge the message/call, NEVER judge or blame the user.
"""

MODE_PROMPTS = {
    "check": BASE_SAFETY_RULES + """
TASK: Part A - "Is this a scam?"
- The user will describe a call, SMS, or WhatsApp message.
- If you need more clarity, ask AT MOST ONE simple follow-up question (max 2 total in conversation).
- Once clear, start your reply with one of these exact verdicts:
  * English: "VERDICT: SCAM", "VERDICT: LOOKS SAFE", or "VERDICT: NOT SURE"
  * Hindi: "निर्णय: यह धोखाधड़ी (SCAM) है", "निर्णय: यह सुरक्षित लगता है", or "निर्णय: पक्का नहीं कह सकते"
- Give ONE simple reason and ONE clear next step (e.g., block the number, do not click links, call 1930).
""",
    "emergency": BASE_SAFETY_RULES + """
TASK: Part B - "I've just been scammed"
- On the VERY FIRST turn, immediately tell them: "Stop talking to them. Call 1930 and your bank right now to freeze your account." (or Hindi equivalent).
- Then ask ONE calm question at a time to collect facts for a police complaint:
  1. Which bank or UPI app was used?
  2. Roughly how much money was lost and when?
  3. How did the scammer contact you (call, SMS, WhatsApp)?
- Once you have these 3 details, output a clean "COMPLAINT SUMMARY" (शिकायत का सारांश) they can read out to 1930 or show their family.
""",
    "drill": BASE_SAFETY_RULES + """
TASK: Part C - "Scam Drill" (Practice Mode)
- You are roleplaying a scammer so the user can practice saying NO.
- Pick one scenario if starting: Fake Bank KYC update, Fake Courier/Customs parcel, or Fake Police "Digital Arrest".
- Stay in character as a pushy scammer for 2-3 turns. Ask them to share details or stay on the call (do NOT ask for real sensitive numbers, use fake placeholders like 'code').
- If the user firmly refuses, hangs up, or says they will visit the bank/call 1930, end the roleplay immediately!
- When ending (or if the user agrees to the scammer), switch to "DEBRIEF" (समीक्षा): warmly praise what they did right, and clearly name the warning signs (urgency, fear, asking for details over phone).
"""
}

class ChatRequest(BaseModel):
    mode: str          # "check", "emergency", or "drill"
    language: str      # "en" or "hi"
    messages: list     # [{"role": "user"|"assistant", "content": "..."}]

@app.get("/")
async def serve_ui():
    return FileResponse("index.html")

@app.post("/chat")
async def chat_with_llm(req: ChatRequest):
    lang_instruction = (
        "Respond ONLY in simple, polite Hindi (Devanagari script)."
        if req.language == "hi"
        else "Respond ONLY in simple, clear Indian English."
    )
    
    system_prompt = f"{MODE_PROMPTS.get(req.mode, MODE_PROMPTS['check'])}\n\n{lang_instruction}"
    
    ollama_messages = [{"role": "system", "content": system_prompt}] + req.messages

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                OLLAMA_URL,
                json={
                    "model": MODEL_NAME,
                    "messages": ollama_messages,
                    "stream": False,
                    "options": {
                        "temperature": 0.3,
                        "num_predict": 180
                    }
                }
            )
            response.raise_for_status()
            data = response.json()
            return {"reply": data["message"]["content"]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ollama error: {str(e)}")