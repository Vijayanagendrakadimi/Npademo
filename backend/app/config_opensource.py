"""
Configuration management for NPA Chatbot - Open Source Version
"""
from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """Application settings for open source version"""
    
    # Application
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    debug: bool = True
    
    # Ollama Configuration (Local LLM)
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2"  # or "mistral", "phi3", etc.
    
    # Embedding Model (Local)
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    # Vector Database
    use_faiss: bool = True
    faiss_index_path: str = "./data/faiss_index"
    
    # Twilio WhatsApp (Optional)
    twilio_account_sid: str = ""
    twilio_auth_token: str = ""
    twilio_whatsapp_number: str = ""
    
    # ERP Integration
    erp_api_url: str = "http://localhost:5001/api/permit"
    erp_api_key: str = "mock-api-key-12345"
    
    # Database
    database_url: str = "sqlite:///./npa_chatbot.db"
    
    # CORS
    allowed_origins: str = "http://localhost:3000,http://localhost:5173"
    
    # Security
    secret_key: str = "change-this-in-production"
    session_timeout: int = 3600
    
    # Logging
    log_level: str = "INFO"
    
    # NPA Website
    npa_website_url: str = "https://nigerianports.gov.ng"
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    @property
    def allowed_origins_list(self) -> List[str]:
        """Convert comma-separated origins to list"""
        return [origin.strip() for origin in self.allowed_origins.split(",")]


# Global settings instance
settings = Settings()
