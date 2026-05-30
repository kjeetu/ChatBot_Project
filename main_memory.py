from fastapi import FastAPI
from pydantic import BaseModel
from ollama import chat

app = FastAPI()

conversation_store = {}


class ChatRequest(BaseModel):
    session_id: str
    question: str


@app.post("/chat")
def chatbot(request: ChatRequest):

    if request.session_id not in conversation_store:
        conversation_store[request.session_id] = []

    messages = conversation_store[request.session_id]

    messages.append(
        {
            "role": "user",
            "content": request.question
        }
    )

    response = chat(
        model="qwen3",
        messages=messages
    )

    answer = response.message.content

    messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    return {
        "session_id": request.session_id,
        "answer": answer
    }