"""
Simple rule-based chatbot - No AI/API required!
Perfect for demo and testing
"""
import logging
from typing import List, Dict, Any, Tuple, Optional
import json
import os

from app.models import ChatMessage, MessageRole

logger = logging.getLogger(__name__)


class SimpleChatbot:
    """Simple rule-based chatbot using keyword matching"""
    
    def __init__(self):
        """Initialize simple chatbot with knowledge base"""
        self.knowledge_base = self._load_knowledge_base()
        logger.info("Simple chatbot initialized (no AI required)")
    
    def _load_knowledge_base(self) -> Dict[str, str]:
        """Load responses from scraped data"""
        kb = {}
        
        # Try to load from scraped data
        data_path = "./data/scraped_data.json"
        if os.path.exists(data_path):
            try:
                with open(data_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    for page in data:
                        title = page.get('title', '').lower()
                        content = page.get('content', '')
                        kb[title] = content
                logger.info(f"Loaded {len(kb)} pages from knowledge base")
            except Exception as e:
                logger.warning(f"Could not load knowledge base: {e}")
        
        # Add default responses
        kb.update(self._get_default_responses())
        return kb
    
    def _get_default_responses(self) -> Dict[str, str]:
        """Get default responses for common questions"""
        return {
            "greeting": """Hello! Welcome to the Nigerian Ports Authority AI Assistant. 

I can help you with:
• Information about NPA services
• Port locations and operations
• Permit applications
• Contact information
• Cargo handling procedures

How can I assist you today?""",
            
            "npa_info": """The Nigerian Ports Authority (NPA) is a federal government agency that governs and operates the ports of Nigeria.

Key Information:
• Established: 1954 (commenced operations in 1955)
• Role: Port administration, marine services, cargo handling
• Major Ports: Lagos (Apapa), Tin Can Island, Port Harcourt, Onne, Calabar, Warri

Mission: To provide world-class port services that facilitate trade and economic development in Nigeria.""",
            
            "services": """NPA provides comprehensive port services:

1. **Cargo Handling**
   - Containerized cargo
   - Break bulk cargo
   - Liquid and dry bulk
   - Roll-on/Roll-off (vehicles)

2. **Permits & Licenses**
   - Vessel entry permits
   - Cargo handling permits
   - Port access passes
   - Stevedoring licenses

3. **Marine Services**
   - Pilotage
   - Towage
   - Mooring

4. **Port Operations**
   - Berth allocation
   - Cargo storage
   - Customs facilitation

Would you like more details on any specific service?""",
            
            "permits": """NPA issues various permits for port operations:

**Types of Permits:**
1. Cargo Handling Permit (valid 12 months)
2. Vessel Entry Permit (apply 48 hours before arrival)
3. Port Access Pass (for personnel and vehicles)
4. Stevedoring License

**Application Process:**
• Submit application online or at NPA offices
• Provide required documentation
• Pay applicable fees
• Wait 5-7 business days for approval

**Required Documents:**
• Company registration certificate
• Tax clearance certificate
• Insurance certificate
• Vessel particulars (for vessel permits)

Would you like to start a permit application?""",
            
            "contact": """**Contact Nigerian Ports Authority:**

**Head Office:**
26-28 Marina, Lagos, Nigeria

**Phone:** +234-1-2715001, +234-1-2715002
**Email:** info@nigerianports.gov.ng
**Website:** www.nigerianports.gov.ng

**Regional Offices:**

**Lagos Port Complex:**
Phone: +234-1-5450101
Email: lagos@nigerianports.gov.ng

**Port Harcourt:**
Phone: +234-84-230101
Email: portharcourt@nigerianports.gov.ng

**Hours:**
Monday-Friday: 8:00 AM - 5:00 PM
Saturday: 9:00 AM - 2:00 PM

**Emergency Hotline:** +234-800-PORTS-NG (24/7)""",
            
            "ports": """**Major Nigerian Ports:**

1. **Lagos Port Complex (Apapa)**
   - Largest and busiest port
   - Container and general cargo

2. **Tin Can Island Port**
   - Container terminal
   - Roll-on/Roll-off operations

3. **Port Harcourt Port**
   - Oil and gas hub
   - General cargo

4. **Onne Port**
   - Oil and gas services
   - Offshore support

5. **Calabar Port**
   - Agricultural exports
   - General cargo

6. **Warri Port**
   - Oil and gas
   - Timber exports

7. **Delta Ports**
   - Koko, Sapele, Burutu

Each port offers specialized services. Which port would you like to know more about?""",
            
            "cargo": """**Cargo Handling Services:**

**Types of Cargo:**
• Containerized cargo
• Break bulk cargo
• Liquid bulk (petroleum, chemicals)
• Dry bulk (grains, minerals)
• Roll-on/Roll-off (vehicles)

**Services Include:**
• Loading and unloading
• Storage and warehousing
• Cargo inspection
• Documentation
• Customs clearance facilitation

**Standard Turnaround Time:**
• Container vessels: 24-48 hours
• Bulk carriers: 3-5 days
• General cargo: 2-4 days

**Cargo Tracking:**
Use our online portal or contact cargo operations for real-time tracking.

Need help with a specific cargo type?""",
            
            "help": """I can help you with:

**Information:**
• About NPA
• Port services
• Port locations
• Contact details
• Cargo handling

**Applications:**
• Permit applications
• License requests

**How to use:**
Just ask me questions in plain English. For example:
• "What is NPA?"
• "Tell me about port services"
• "I want to apply for a permit"
• "How can I contact NPA?"

What would you like to know?"""
        }
    
    async def generate_response(
        self,
        query: str,
        chat_history: List[ChatMessage],
        workflow_context: Optional[Dict[str, Any]] = None
    ) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Generate response using keyword matching
        
        Args:
            query: User's query
            chat_history: Previous conversation messages
            workflow_context: Current workflow state if any
            
        Returns:
            Tuple of (response_text, source_documents)
        """
        query_lower = query.lower()
        
        # Check for greetings
        if any(word in query_lower for word in ['hello', 'hi', 'hey', 'greetings', 'good morning', 'good afternoon']):
            return self.knowledge_base["greeting"], []
        
        # Check for help requests
        if any(word in query_lower for word in ['help', 'what can you do', 'how to use']):
            return self.knowledge_base["help"], []
        
        # Check for NPA information
        if any(phrase in query_lower for phrase in ['what is npa', 'about npa', 'nigerian ports authority', 'tell me about npa']):
            return self.knowledge_base["npa_info"], []
        
        # Check for services
        if any(word in query_lower for word in ['services', 'what do you offer', 'what does npa provide']):
            return self.knowledge_base["services"], []
        
        # Check for permits
        if any(word in query_lower for word in ['permit', 'license', 'application', 'apply']):
            return self.knowledge_base["permits"], []
        
        # Check for contact information
        if any(word in query_lower for word in ['contact', 'phone', 'email', 'address', 'reach', 'call']):
            return self.knowledge_base["contact"], []
        
        # Check for ports
        if any(word in query_lower for word in ['ports', 'port locations', 'which ports', 'lagos port', 'port harcourt']):
            return self.knowledge_base["ports"], []
        
        # Check for cargo
        if any(word in query_lower for word in ['cargo', 'shipping', 'freight', 'goods', 'container']):
            return self.knowledge_base["cargo"], []
        
        # Search in loaded knowledge base
        for title, content in self.knowledge_base.items():
            if any(word in title for word in query_lower.split()):
                return content[:500] + "...\n\nWould you like more specific information?", []
        
        # Default response
        return self._get_default_response(), []
    
    def _get_default_response(self) -> str:
        """Default response when no match found"""
        return """I'm not sure I understand that question. 

I can help you with:
• Information about NPA and its services
• Port locations and operations
• Permit applications
• Contact information
• Cargo handling procedures

Could you please rephrase your question or ask about one of these topics?

You can also:
• Visit: https://nigerianports.gov.ng
• Call: +234-1-2715001
• Email: info@nigerianports.gov.ng"""
