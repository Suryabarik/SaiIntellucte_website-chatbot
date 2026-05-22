from fastapi import FastAPI
from pydantic import BaseModel

from scraper import fetch_website_content
from ai import ask_ai

app = FastAPI()

class ChatRequest(BaseModel):
    question: str

@app.post("/chat")

async def chat(req: ChatRequest):

    website_content = fetch_website_content()

    answer = ask_ai(
        website_content,
        req.question
    )

    return {
        "answer": answer
    }