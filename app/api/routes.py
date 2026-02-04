from fastapi import APIRouter
from app.models.schemas import AskRequest, AskResponse
from app.services.llm_service import get_answer

router = APIRouter()

@router.post("/ask", response_model=AskResponse)
async def ask(request: AskRequest):
    """
    POST endpoint to ask a technical question to the LLM.
    Returns the answer along with the prompt used and model name.
    """
    result = await get_answer(request.question, request.model)
    return result
