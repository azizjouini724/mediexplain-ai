from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field
class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    question: str = Field(min_length=3, max_length=500)

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"}
@app.get("/about")
def about():
    return {"project": "MediExplain AI", "version": "1.0.0", "description": "An AI-powered medical explanation tool."}

@app.post("/api/chat")
def chat(request: ChatRequest):
    return {"answer": f"Réponse simulée à : {request.question}"}