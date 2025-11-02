"""
RAG (Retrieval-Augmented Generation) Engine - Open Source Version
Uses Ollama for local LLM instead of OpenAI
"""
import logging
from typing import List, Dict, Any, Tuple, Optional
import os

from langchain_community.llms import Ollama
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.prompts import ChatPromptTemplate
from langchain_community.vectorstores import FAISS

from app.config_opensource import settings
from app.models import ChatMessage, MessageRole

logger = logging.getLogger(__name__)


class RAGEngine:
    """RAG Engine for context-aware responses using open source models"""
    
    def __init__(self):
        """Initialize RAG engine with Ollama and local embeddings"""
        try:
            # Initialize Ollama (local LLM)
            self.llm = Ollama(
                base_url=settings.ollama_base_url,
                model=settings.ollama_model,
                temperature=0.7
            )
            logger.info(f"Initialized Ollama with model: {settings.ollama_model}")
            
            # Initialize local embeddings
            self.embeddings = HuggingFaceEmbeddings(
                model_name=settings.embedding_model,
                model_kwargs={'device': 'cpu'}
            )
            logger.info(f"Initialized embeddings: {settings.embedding_model}")
            
            self.vector_store = None
            self._load_vector_store()
            
            # System prompt for NPA chatbot
            self.system_prompt = """You are an intelligent assistant for the Nigerian Ports Authority (NPA). 
Your role is to help users with information about NPA services, port operations, and assist with workflows like permit applications.

Key responsibilities:
1. Answer questions about NPA services, ports, and operations
2. Guide users through permit application processes
3. Provide accurate information based on the knowledge base
4. Be professional, helpful, and concise
5. If you don't know something, admit it and suggest contacting NPA directly

When a user wants to apply for a permit, collect the following information:
- Applicant name
- Company name
- Email address
- Phone number
- Cargo type
- Vessel name
- Expected arrival date
- Port location
- Any additional information

Use the context provided from the knowledge base to answer questions accurately."""
            
        except Exception as e:
            logger.error(f"Error initializing RAG engine: {str(e)}", exc_info=True)
            raise
    
    def _load_vector_store(self):
        """Load vector store from disk"""
        try:
            if settings.use_faiss:
                index_path = settings.faiss_index_path
                if os.path.exists(index_path):
                    self.vector_store = FAISS.load_local(
                        index_path,
                        self.embeddings,
                        allow_dangerous_deserialization=True
                    )
                    logger.info("Vector store loaded successfully")
                else:
                    logger.warning(f"Vector store not found at {index_path}")
            
        except Exception as e:
            logger.error(f"Error loading vector store: {str(e)}", exc_info=True)
    
    async def generate_response(
        self,
        query: str,
        chat_history: List[ChatMessage],
        workflow_context: Optional[Dict[str, Any]] = None
    ) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Generate AI response using RAG with Ollama
        
        Args:
            query: User's query
            chat_history: Previous conversation messages
            workflow_context: Current workflow state if any
            
        Returns:
            Tuple of (response_text, source_documents)
        """
        try:
            # Retrieve relevant context from vector store
            context_docs = []
            if self.vector_store:
                try:
                    results = self.vector_store.similarity_search_with_score(query, k=3)
                    context_docs = [
                        {
                            "content": doc.page_content,
                            "metadata": doc.metadata,
                            "score": float(score)
                        }
                        for doc, score in results
                    ]
                except Exception as e:
                    logger.warning(f"Vector search failed: {str(e)}")
            
            # Build context string
            context_str = self._build_context_string(context_docs)
            
            # Build workflow context if exists
            workflow_str = ""
            if workflow_context:
                workflow_str = f"\n\nCurrent workflow: {workflow_context.get('workflow_type', 'none')}"
                workflow_str += f"\nWorkflow status: {workflow_context.get('status', 'none')}"
            
            # Build conversation history
            history_str = ""
            for msg in chat_history[-5:]:  # Last 5 messages
                role = "User" if msg.role == MessageRole.USER else "Assistant"
                history_str += f"\n{role}: {msg.content}"
            
            # Build complete prompt
            prompt = f"""{self.system_prompt}

Context from knowledge base:
{context_str}
{workflow_str}

Conversation history:
{history_str}

User: {query}

Assistant:"""
            
            # Generate response using Ollama
            try:
                response = self.llm.invoke(prompt)
                return response, context_docs
            except Exception as e:
                logger.error(f"Ollama generation failed: {str(e)}", exc_info=True)
                return self._get_fallback_response(query), []
            
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}", exc_info=True)
            return self._get_fallback_response(query), []
    
    def _build_context_string(self, context_docs: List[Dict[str, Any]]) -> str:
        """Build context string from retrieved documents"""
        if not context_docs:
            return ""
        
        context_parts = []
        for i, doc in enumerate(context_docs, 1):
            source = doc.get("metadata", {}).get("source", "Unknown")
            content = doc.get("content", "")
            context_parts.append(f"[Source {i}: {source}]\n{content}")
        
        return "\n\n".join(context_parts)
    
    def _get_fallback_response(self, query: str) -> str:
        """Provide fallback response when RAG fails"""
        return """I apologize, but I'm having trouble processing your request at the moment. 
        
For immediate assistance, please:
- Visit the NPA website: https://nigerianports.gov.ng
- Call NPA customer service: +234-1-XXXXXXX
- Email: info@nigerianports.gov.ng

How else can I help you today?"""
