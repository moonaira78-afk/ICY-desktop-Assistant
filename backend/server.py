import os
import time
from pathlib import Path
from collections import defaultdict

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from groq import Groq

# Find the main AI DESKTOP ASSISTANT folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load the private Groq key from the main .env file
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise RuntimeError(
        "GROQ_API_KEY is missing from the main project .env file."
    )

client = Groq(api_key=API_KEY)

MODEL = "openai/gpt-oss-120b"

app = FastAPI(title="ICY Secure Backend")

# Temporary basic rate limiting
request_history = defaultdict(list)

RATE_LIMIT = 10
WINDOW_SECONDS = 60


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)


@app.get("/")
def home():
    return {"status": "ICY backend is running"}


@app.post("/chat")
def chat(data: ChatRequest, request: Request):

    ip = request.client.host if request.client else "unknown"
    now = time.time()

    recent = [
        timestamp
        for timestamp in request_history[ip]
        if now - timestamp < WINDOW_SECONDS
    ]

    if len(recent) >= RATE_LIMIT:
        raise HTTPException(
            status_code=429,
            detail="Too many requests. Please wait."
        )

    recent.append(now)
    request_history[ip] = recent

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are ICY, a helpful personal AI assistant. "
                        "Be friendly, intelligent, clear and respectful. "
                        "Answer in the language used by the user."
                    )
                },
                {
                    "role": "user",
                    "content": data.message
                }
            ],
            temperature=0.7,
            max_tokens=1000
        )

        answer = response.choices[0].message.content

        return {
            "answer": answer or "I couldn't generate a response."
        }

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="ICY could not get a response from its AI service."
        )