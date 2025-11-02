"""
Main FastAPI application for NPA Chatbot
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logging

from app.config import settings
from app.chat import router as chat_router
from app.workflows import router as workflow_router
from app.whatsapp import router as whatsapp_router

logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Starting NPA Chatbot API...")
    logger.info(f"Environment: {settings.app_env}")
    logger.info(f"Using FAISS: {settings.use_faiss}")
    yield
    logger.info("🛑 Shutting down NPA Chatbot API...")


app = FastAPI(
    title="NPA AI Chatbot API",
    description="Intelligent chatbot for Nigerian Ports Authority",
    version="1.0.0",
    lifespan=lifespan
)


allowed_origins = [
    "http://localhost:3000",
    "http://localhost:3001",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:3001",
]


if hasattr(settings, "allowed_origins_list") and settings.allowed_origins_list:
    allowed_origins.extend(settings.allowed_origins_list)

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(set(allowed_origins)),  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logger.info(f"CORS allowed origins: {allowed_origins}")

@app.get("/")
async def root():
    """Root endpoint - health check"""
    return {
        "status": "healthy",
        "service": "NPA AI Chatbot",
        "version": "1.0.0",
        "environment": settings.app_env
    }


@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "components": {
            "api": "operational",
            "vector_db": "operational" if settings.use_faiss else "not_configured",
            "llm": "operational" if settings.openai_api_key else "not_configured"
        }
    }

app.include_router(chat_router, prefix="/api/chat", tags=["Chat"])
app.include_router(workflow_router, prefix="/api/workflow", tags=["Workflows"])
app.include_router(whatsapp_router, prefix="/api/whatsapp", tags=["WhatsApp"])

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Handle all uncaught exceptions globally"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "message": str(exc) if settings.debug else "An error occurred"
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.app_host if hasattr(settings, "app_host") else "0.0.0.0",
        port=settings.app_port if hasattr(settings, "app_port") else 8000,
        reload=True
    )
