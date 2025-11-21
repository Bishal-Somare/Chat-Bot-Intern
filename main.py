from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from groq import Groq
import logging
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


GROQ_API_KEY = os.getenv("GROQ_API_KEY", "api from grok")

client = Groq(api_key=GROQ_API_KEY)

class ChatRequest(BaseModel):
    message: str

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.mount("/static", StaticFiles(directory="static"), name="static")

active_model = "llama-3.1-8b-instant"

def get_bot_response(user_message: str) -> str:
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are Bishal Bot, a friendly and helpful assistant."},
                {"role": "user", "content": user_message}
            ],
            model=active_model,
            temperature=0.8,
            max_tokens=512,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        logger.error(f"Chat failed: {e}")
        return "Oops! Something went wrong. Please try again."

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    reply = get_bot_response(request.message)
    return {"reply": reply}

@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <title>Bishal Chat Bot</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="/static/style.css" />
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" />
</head>
<body>
    <div class="container">
        <header class="chat-header">
            <div class="bot-info">
                <i class="fa-solid fa-robot"></i>
                <h3>Bishal Chat Bot</h3>
            </div>
        </header>
        <div id="chatbox" class="chatbox"></div>
        <div class="input-area">
            <input id="inputMessage" type="text" placeholder="Type a message..." autocomplete="off" />
            <button id="sendBtn">
                <i class="fa-solid fa-paper-plane"></i>
            </button>
        </div>
    </div>
    <script src="/static/script.js"></script>
</body>
</html>"""
    return HTMLResponse(content=html_content)

@app.get("/health")
async def health():
    return {"status": "ok", "model": active_model}