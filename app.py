from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import chat
from pydantic import BaseModel

class Request(BaseModel):
    history: list
    message: str

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/chat_endpoint")
def chat_endpoint(req: Request):
    history = [
        {"role": "system", "content": "You are a helpful assistant"}
    ] + req.history
    message = chat.chat(req.message, history)
    return {"message": message}