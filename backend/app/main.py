from fastapi import FastAPI, HTTPException
from app.domain.errors import LLMError
from pydantic import BaseModel, ConfigDict, Field
from app.application.system_prompt import SYSTEM_PROMPT
from app.application.use_cases.ask_question import AskQuestion
from app.infrastructure.ai.llm_client import GeminiProvider
class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    question: str = Field(min_length=3, max_length=500)

ask_question_use_case = AskQuestion(GeminiProvider(SYSTEM_PROMPT))
app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"}
@app.get("/about")
def about():
    return {"project": "MediExplain AI", "version": "1.0.0", "description": "An AI-powered medical explanation tool."}

@app.post("/api/chat")
def chat(request: ChatRequest):
    try:
        return {"answer": ask_question_use_case.execute(request.question)}
    except LLMError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)