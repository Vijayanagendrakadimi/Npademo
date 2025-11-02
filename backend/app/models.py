"""
Pydantic models for request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class MessageRole(str, Enum):
    """Message role enum"""
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class ChatMessage(BaseModel):
    """Chat message model"""
    role: MessageRole
    content: str
    timestamp: Optional[datetime] = None


# ✅ UPDATED
class ChatRequest(BaseModel):
    """Chat request model"""
    message: str = Field(..., min_length=1, max_length=2000)
    # Removed session_id for stateless chat
    context: Optional[Dict[str, Any]] = None


# ✅ UPDATED
class ChatResponse(BaseModel):
    """Chat response model"""
    message: str
    # Removed session_id for stateless chat
    sources: Optional[List[Dict[str, Any]]] = None
    workflow_triggered: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class PermitApplicationStatus(str, Enum):
    """Permit application status"""
    COLLECTING = "collecting"
    COMPLETED = "completed"
    SUBMITTED = "submitted"
    ERROR = "error"


class PermitApplication(BaseModel):
    """Permit application model"""
    applicant_name: Optional[str] = None
    company_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    cargo_type: Optional[str] = None
    vessel_name: Optional[str] = None
    expected_arrival_date: Optional[str] = None
    port_location: Optional[str] = None
    additional_info: Optional[str] = None
    status: PermitApplicationStatus = PermitApplicationStatus.COLLECTING


class PermitSubmissionRequest(BaseModel):
    """Permit submission request"""
    session_id: str
    application: PermitApplication


class PermitSubmissionResponse(BaseModel):
    """Permit submission response"""
    success: bool
    application_id: Optional[str] = None
    message: str
    erp_response: Optional[Dict[str, Any]] = None


class WhatsAppMessage(BaseModel):
    """WhatsApp incoming message model"""
    From: str
    To: str
    Body: str
    MessageSid: str
    AccountSid: str


class SessionData(BaseModel):
    """Session data model"""
    session_id: str
    messages: List[ChatMessage] = []
    workflow_state: Optional[Dict[str, Any]] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class DocumentChunk(BaseModel):
    """Document chunk for vector storage"""
    content: str
    metadata: Dict[str, Any]
    embedding: Optional[List[float]] = None


class SearchResult(BaseModel):
    """Search result from vector DB"""
    content: str
    score: float
    metadata: Dict[str, Any]
