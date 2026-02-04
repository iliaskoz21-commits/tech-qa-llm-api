from pydantic import BaseModel

# Request schema for /api/ask
class AskRequest(BaseModel):
    question: str
    model: str = "mistral:latest"

# Response schema for /api/ask
class AskResponse(BaseModel):
    answer: str
    prompt_used: str
    model_used: str
