"""
ArchitectAI FastAPI Backend
Main application entry point with routes and lifecycle management.
"""
from contextlib import asynccontextmanager
from typing import Dict, Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from backend.config import settings
from backend.database import init_db, close_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager.
    Handles startup and shutdown events.
    """
    # Startup
    print("🚀 Starting ArchitectAI backend...")

    # Ensure directories exist
    settings.ensure_directories()
    print(f"✓ Upload directory: {settings.UPLOAD_DIR}")
    print(f"✓ Output directory: {settings.OUTPUT_DIR}")

    # Initialize database
    await init_db()

    print(f"✓ Server starting on {settings.HOST}:{settings.PORT}")
    print("✓ ArchitectAI backend ready!")

    yield

    # Shutdown
    print("\n🛑 Shutting down ArchitectAI backend...")
    await close_db()
    print("✓ Shutdown complete")


# Initialize FastAPI app
app = FastAPI(
    title="ArchitectAI API",
    description="Enterprise Architecture AI Agent Backend",
    version="1.0.0",
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================================
# Health Check Routes
# ============================================================================

@app.get("/")
async def root() -> Dict[str, str]:
    """Root endpoint - API information."""
    return {
        "name": "ArchitectAI API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
    }


@app.get("/health")
async def health_check() -> Dict[str, Any]:
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "architectai-backend",
        "model_default": settings.MODEL_DEFAULT,
        "model_powerful": settings.MODEL_POWERFUL,
    }


# ============================================================================
# Conversation Routes
# ============================================================================

@app.get("/api/conversations")
async def list_conversations() -> Dict[str, Any]:
    """List all conversations."""
    # TODO: Implement database query
    return {
        "conversations": [],
        "total": 0,
    }


@app.post("/api/conversations")
async def create_conversation(title: str = "New Conversation") -> Dict[str, Any]:
    """Create a new conversation."""
    # TODO: Implement database insertion
    return {
        "id": "placeholder-id",
        "title": title,
        "message": "Conversation endpoint - implementation pending",
    }


@app.get("/api/conversations/{conversation_id}")
async def get_conversation(conversation_id: str) -> Dict[str, Any]:
    """Get a specific conversation with messages."""
    # TODO: Implement database query
    return {
        "id": conversation_id,
        "title": "Sample Conversation",
        "messages": [],
    }


@app.delete("/api/conversations/{conversation_id}")
async def delete_conversation(conversation_id: str) -> Dict[str, str]:
    """Delete a conversation."""
    # TODO: Implement database deletion
    return {
        "message": f"Conversation {conversation_id} deleted",
    }


# ============================================================================
# Message Routes
# ============================================================================

@app.post("/api/conversations/{conversation_id}/messages")
async def send_message(conversation_id: str, content: str, role: str = "user") -> Dict[str, Any]:
    """Send a message in a conversation."""
    # TODO: Implement message storage and AI response
    return {
        "id": "placeholder-message-id",
        "conversation_id": conversation_id,
        "role": role,
        "content": content,
        "message": "Message endpoint - implementation pending",
    }


# ============================================================================
# Memory Routes
# ============================================================================

@app.get("/api/memories")
async def list_memories(category: str | None = None) -> Dict[str, Any]:
    """List all memories, optionally filtered by category."""
    # TODO: Implement database query
    return {
        "memories": [],
        "total": 0,
        "category": category,
    }


@app.post("/api/memories")
async def create_memory(
    category: str,
    key: str,
    value: str,
    source: str | None = None,
) -> Dict[str, Any]:
    """Create a new memory."""
    # TODO: Implement database insertion
    return {
        "id": "placeholder-memory-id",
        "category": category,
        "key": key,
        "value": value,
        "message": "Memory endpoint - implementation pending",
    }


@app.delete("/api/memories/{memory_id}")
async def delete_memory(memory_id: str) -> Dict[str, str]:
    """Delete a memory."""
    # TODO: Implement database deletion
    return {
        "message": f"Memory {memory_id} deleted",
    }


# ============================================================================
# Document Routes
# ============================================================================

@app.get("/api/documents")
async def list_documents(conversation_id: str | None = None) -> Dict[str, Any]:
    """List all documents, optionally filtered by conversation."""
    # TODO: Implement database query
    return {
        "documents": [],
        "total": 0,
    }


@app.post("/api/documents/upload")
async def upload_document() -> Dict[str, Any]:
    """Upload and process a document."""
    # TODO: Implement file upload and text extraction
    return {
        "id": "placeholder-document-id",
        "message": "Document upload endpoint - implementation pending",
    }


@app.get("/api/documents/{document_id}")
async def get_document(document_id: str) -> Dict[str, Any]:
    """Get document metadata and content."""
    # TODO: Implement database query
    return {
        "id": document_id,
        "message": "Document retrieval endpoint - implementation pending",
    }


@app.delete("/api/documents/{document_id}")
async def delete_document(document_id: str) -> Dict[str, str]:
    """Delete a document."""
    # TODO: Implement database deletion and file cleanup
    return {
        "message": f"Document {document_id} deleted",
    }


# ============================================================================
# Skill Routes
# ============================================================================

@app.get("/api/skills")
async def list_skills(active_only: bool = True) -> Dict[str, Any]:
    """List all available skills."""
    # TODO: Implement database query
    return {
        "skills": [],
        "total": 0,
    }


@app.post("/api/skills")
async def create_skill(
    name: str,
    slug: str,
    description: str,
    system_prompt: str,
) -> Dict[str, Any]:
    """Create a new custom skill."""
    # TODO: Implement database insertion
    return {
        "id": "placeholder-skill-id",
        "name": name,
        "slug": slug,
        "message": "Skill creation endpoint - implementation pending",
    }


@app.get("/api/skills/{skill_id}")
async def get_skill(skill_id: str) -> Dict[str, Any]:
    """Get a specific skill."""
    # TODO: Implement database query
    return {
        "id": skill_id,
        "message": "Skill retrieval endpoint - implementation pending",
    }


@app.put("/api/skills/{skill_id}")
async def update_skill(skill_id: str) -> Dict[str, Any]:
    """Update a skill."""
    # TODO: Implement database update
    return {
        "id": skill_id,
        "message": "Skill update endpoint - implementation pending",
    }


@app.delete("/api/skills/{skill_id}")
async def delete_skill(skill_id: str) -> Dict[str, str]:
    """Delete a custom skill."""
    # TODO: Implement database deletion (prevent deletion of builtin skills)
    return {
        "message": f"Skill {skill_id} deleted",
    }


# ============================================================================
# Error Handlers
# ============================================================================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Handle HTTP exceptions."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code,
        },
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions."""
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc),
        },
    )


# ============================================================================
# Development Server
# ============================================================================

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True,
        log_level="info",
    )
