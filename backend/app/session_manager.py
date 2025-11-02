"""
Session management for chat conversations
"""
from typing import Dict, Optional
from datetime import datetime, timedelta
import logging

from app.models import SessionData, ChatMessage

logger = logging.getLogger(__name__)


class SessionManager:
    """Manages chat sessions and conversation state"""
    
    def __init__(self, session_timeout: int = 3600):
        """
        Initialize session manager
        
        Args:
            session_timeout: Session timeout in seconds (default 1 hour)
        """
        self.sessions: Dict[str, SessionData] = {}
        self.session_timeout = session_timeout
    
    def get_session(self, session_id: str) -> SessionData:
        """
        Get or create a session
        
        Args:
            session_id: Session identifier
            
        Returns:
            SessionData object
        """
        # Clean expired sessions periodically
        self._cleanup_expired_sessions()
        
        if session_id not in self.sessions:
            self.sessions[session_id] = SessionData(session_id=session_id)
            logger.info(f"Created new session: {session_id}")
        else:
            # Update last accessed time
            self.sessions[session_id].updated_at = datetime.utcnow()
        
        return self.sessions[session_id]
    
    def add_message(self, session_id: str, message: ChatMessage):
        """
        Add a message to session history
        
        Args:
            session_id: Session identifier
            message: ChatMessage to add
        """
        session = self.get_session(session_id)
        session.messages.append(message)
        session.updated_at = datetime.utcnow()
        logger.debug(f"Added message to session {session_id}: {message.role}")
    
    def update_workflow_state(self, session_id: str, workflow_state: Dict):
        """
        Update workflow state for a session
        
        Args:
            session_id: Session identifier
            workflow_state: Workflow state dictionary
        """
        session = self.get_session(session_id)
        if session.workflow_state is None:
            session.workflow_state = {}
        session.workflow_state.update(workflow_state)
        session.updated_at = datetime.utcnow()
        logger.info(f"Updated workflow state for session {session_id}")
    
    def get_workflow_state(self, session_id: str) -> Optional[Dict]:
        """
        Get workflow state for a session
        
        Args:
            session_id: Session identifier
            
        Returns:
            Workflow state dictionary or None
        """
        session = self.get_session(session_id)
        return session.workflow_state
    
    def clear_session(self, session_id: str):
        """
        Clear a session
        
        Args:
            session_id: Session identifier
        """
        if session_id in self.sessions:
            del self.sessions[session_id]
            logger.info(f"Cleared session: {session_id}")
    
    def _cleanup_expired_sessions(self):
        """Remove expired sessions"""
        now = datetime.utcnow()
        expired_sessions = []
        
        for session_id, session in self.sessions.items():
            age = (now - session.updated_at).total_seconds()
            if age > self.session_timeout:
                expired_sessions.append(session_id)
        
        for session_id in expired_sessions:
            del self.sessions[session_id]
            logger.info(f"Removed expired session: {session_id}")
    
    def get_active_sessions_count(self) -> int:
        """Get count of active sessions"""
        return len(self.sessions)
