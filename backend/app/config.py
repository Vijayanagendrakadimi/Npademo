"""
Configuration management for NPA Chatbot
"""
from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    debug: bool = True
    
    # OpenAI
    openai_api_key: str = ""
    openai_model: str = "gpt-4-turbo-preview"
    embedding_model: str = "text-embedding-3-small"
    
    # Vector Database
    use_faiss: bool = True
    faiss_index_path: str = "./data/faiss_index"
    pinecone_api_key: str = ""
    pinecone_environment: str = ""
    pinecone_index_name: str = "npa-knowledge"
    
    # Twilio WhatsApp
    twilio_account_sid: str = ""
    twilio_auth_token: str = ""
    twilio_whatsapp_number: str = ""
    
    # ERP Integration
    erp_api_url: str = "http://localhost:5001/api/permit"
    erp_api_key: str = "mock-api-key-12345"
    
    # Database
    database_url: str = "sqlite:///./npa_chatbot.db"
    
    # CORS
    allowed_origins: str = "http://localhost:3000,http://localhost:3001,http://localhost:5173"
    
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
