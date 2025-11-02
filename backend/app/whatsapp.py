"""
WhatsApp integration via Twilio
"""
from fastapi import APIRouter, Request, Form, HTTPException
from twilio.twiml.messaging_response import MessagingResponse
from twilio.rest import Client
from typing import Optional
import logging

from app.config import settings
try:
    from app.rag_engine import RAGEngine
except:
    from app.simple_chatbot import SimpleChatbot as RAGEngine
from app.session_manager import SessionManager
from app.models import ChatMessage, MessageRole

logger = logging.getLogger(__name__)
router = APIRouter()

# Initialize components
rag_engine = RAGEngine()
session_manager = SessionManager()

# Twilio client
twilio_client = None
if settings.twilio_account_sid and settings.twilio_auth_token:
    try:
        twilio_client = Client(settings.twilio_account_sid, settings.twilio_auth_token)
        logger.info("Twilio client initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize Twilio client: {str(e)}")


@router.post("/webhook")
async def whatsapp_webhook(
    From: str = Form(...),
    To: str = Form(...),
    Body: str = Form(...),
    MessageSid: str = Form(...),
    AccountSid: str = Form(...)
):
    """
    Webhook endpoint for incoming WhatsApp messages from Twilio
    """
    try:
        logger.info(f"Received WhatsApp message from {From}: {Body}")
        
        # Use phone number as session ID (normalize it)
        session_id = From.replace("whatsapp:", "").replace("+", "")
        
        # Get or create session
        session = session_manager.get_session(session_id)
        
        # Add user message to session
        user_message = ChatMessage(
            role=MessageRole.USER,
            content=Body
        )
        session_manager.add_message(session_id, user_message)
        
        # Generate AI response
        ai_response, sources = await rag_engine.generate_response(
            query=Body,
            chat_history=session.messages,
            workflow_context=session.workflow_state
        )
        
        # Add assistant message to session
        assistant_message = ChatMessage(
            role=MessageRole.ASSISTANT,
            content=ai_response
        )
        session_manager.add_message(session_id, assistant_message)
        
        # Create Twilio response
        response = MessagingResponse()
        response.message(ai_response)
        
        logger.info(f"Sent WhatsApp response to {From}")
        
        return str(response)
        
    except Exception as e:
        logger.error(f"Error processing WhatsApp message: {str(e)}", exc_info=True)
        
        # Send error message to user
        response = MessagingResponse()
        response.message(
            "I apologize, but I'm having trouble processing your message. "
            "Please try again or contact NPA support."
        )
        return str(response)


@router.post("/send")
async def send_whatsapp_message(to: str, message: str):
    """
    Send a WhatsApp message (for testing or proactive messaging)
    """
    if not twilio_client:
        raise HTTPException(
            status_code=503,
            detail="WhatsApp service not configured"
        )
    
    try:
        # Ensure phone number has whatsapp: prefix
        if not to.startswith("whatsapp:"):
            to = f"whatsapp:{to}"
        
        message_obj = twilio_client.messages.create(
            from_=settings.twilio_whatsapp_number,
            to=to,
            body=message
        )
        
        logger.info(f"Sent WhatsApp message to {to}: {message_obj.sid}")
        
        return {
            "success": True,
            "message_sid": message_obj.sid,
            "to": to
        }
        
    except Exception as e:
        logger.error(f"Error sending WhatsApp message: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/status")
async def whatsapp_status():
    """
    Check WhatsApp integration status
    """
    return {
        "configured": twilio_client is not None,
        "account_sid": settings.twilio_account_sid[:10] + "..." if settings.twilio_account_sid else None,
        "whatsapp_number": settings.twilio_whatsapp_number
    }
