from fastapi import FastAPI
from pydantic import BaseModel
from ollama import chat

app = FastAPI()


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "status": "running"
    }


@app.post("/chat")
def chatbot(request: ChatRequest):

    response = chat(
        model="qwen3:8b",
        messages=[
            {
                "role": "user",
                "content": request.question
            }
        ]
    )

    return {
        "answer": response.message.content
    }