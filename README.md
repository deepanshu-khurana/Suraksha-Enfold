# 🛡️ Suraksha Voice - Scam Shield

**Suraksha Voice** is a voice-first, bilingual (English & Hindi) AI assistant designed specifically to protect senior citizens (ages 50–65+) in India from phone, SMS, and WhatsApp scams. Powered by a local LLM via Ollama and a FastAPI backend, it provides calm, simple, and actionable guidance without asking for sensitive personal information.

---

## ✨ Key Features

### 1. Three Dedicated Protection Modes
* **🔍 Scam Checker ("Is this a scam?"):** Users can describe a suspicious call or paste/read out an SMS/WhatsApp message. The AI asks at most one clarifying question before delivering a clear verdict (`SCAM`, `LOOKS SAFE`, or `NOT SURE`) along with a simple reason and next step.
* **🚨 Emergency Response ("I've just been scammed"):** Immediately instructs the user to stop engaging with the scammer, call the **National Cybercrime Helpline (1930)**, and contact their bank to freeze accounts. It then calmly gathers three key facts (bank/UPI app, approximate amount & time, contact method) to generate a clean **Complaint Summary** ready to be read to authorities.
* **🎯 Practice Scam Drill:** An interactive roleplay mode where the AI acts as a pushy scammer using common Indian fraud scripts (Fake Bank KYC, Fake Courier/Customs Parcel, or Fake Police "Digital Arrest"). Once the user refuses or hangs up, the AI provides a supportive **Debrief** highlighting what they did well and the red flags involved.

### 2. Senior-Friendly & Accessible Design
* **Voice-First Interface:** Built-in browser Speech-to-Text (`Tap & Speak`) and Text-to-Speech (spoken slightly slower for clarity) so users don't have to struggle with small keyboards.
* **Bilingual Support:** Instant one-tap switching between **Indian English** and **Hindi (Devanagari script)**.
* **High-Contrast, Large UI:** Large buttons, readable font sizes, and clear color-coding for emergency actions.

### 3. Strict Privacy & Safety Guardrails
* **100% Local AI Processing:** Runs locally using Ollama (`qwen2.5-coder:1.5b`), ensuring sensitive user descriptions never leave their machine.
* **Built-in AI Safety Rules:** The system prompt strictly forbids the AI from asking for OTPs, PINs, CVVs, passwords, or full account numbers, and restricts recommendations strictly to official channels (`1930` and `cybercrime.gov.in`).

---

## 🛠️ Prerequisites

Before running the application, ensure you have the following installed:
1. **Python 3.8+**
2. **Ollama** (installed and running locally) — [Download Ollama](https://ollama.com/)
3. **Google Chrome** or **Microsoft Edge** (recommended for full Web Speech API voice recognition support).

---

## 🚀 How to Run

### Step 1: Set up the Local AI Model (Ollama)
Open your terminal and pull the required model specified in `backend.py`:
```bash
ollama pull qwen2.5-coder:1.5b
```
Ensure the Ollama background service is running (`ollama serve` if it isn't already running automatically).

### Step 2: Install Python Dependencies
Navigate to the project folder containing `backend.py` and `index.html`, and install FastAPI, Uvicorn, and HTTPX:
```bash
pip install fastapi uvicorn httpx
```

### Step 3: Start the Backend Server
Run the FastAPI server using Uvicorn:
```bash
uvicorn backend:app --reload --host 0.0.0.0 --port 8000
```

### Step 4: Open the Application
Open your web browser (Chrome/Edge recommended for microphone support) and go to:
```text
http://localhost:8000
```

---

## 📁 Project Structure

```text
├── backend.py      # FastAPI server, safety rules, mode prompts, and Ollama integration
├── index.html      # Single-file responsive UI with Web Speech API (Voice Input/Output)
└── README.md       # Project documentation and setup guide
```

---

## ⚠️ Important Disclaimer
This tool is an educational and assistive aid. In the event of an active financial fraud in India, always dial **1930** immediately or report the incident at **[cybercrime.gov.in](https://cybercrime.gov.in/)**.