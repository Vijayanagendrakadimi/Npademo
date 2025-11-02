"""
Chat endpoint (no session handling)
"""
from fastapi import APIRouter, HTTPException
import logging
from datetime import datetime

from app.models import ChatRequest, ChatResponse
from app.config import settings
try:
    from app.rag_engine import RAGEngine
    use_ai = True
except ImportError:
    from app.simple_chatbot import SimpleChatbot as RAGEngine
    use_ai = False

logger = logging.getLogger(__name__)
router = APIRouter()

rag_engine = RAGEngine()


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint - processes user messages and returns AI responses
    (no session handling)
    """
    try:
        logger.info(f"User message: {request.message}")

        workflow_triggered = detect_workflow(request.message)

        ai_response, sources = await rag_engine.generate_response(
            query=request.message,
            chat_history=[],      
            workflow_context=None  
        )

        return ChatResponse(
            message=ai_response,
            session_id=None,
            sources=sources,
            workflow_triggered=workflow_triggered,
            timestamp=datetime.utcnow()
        )

    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Chat processing failed: {str(e)}")


def detect_workflow(message: str) -> str | None:
    """
    Detect if a message triggers a workflow
    """
    message_lower = message.lower()

    permit_keywords = [
        "apply for permit",
        "permit application",
        "need a permit",
        "get a permit",
        "port permit",
        "cargo permit",
        "vessel permit",
    ]

    for keyword in permit_keywords:
        if keyword in message_lower:
            return "permit_application"

    return None
