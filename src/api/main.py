# ============================================================================
# RAG API Layer
# ============================================================================
# Purpose: Provide a RESTful interface for the RAG system
# This module:
#   1. Sets up a FastAPI application
#   2. Defines request/response models
#   3. Exposes a /query endpoint to run the RAG pipeline
# ============================================================================

# Import FastAPI components
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
# Import typing for type hinting
from typing import List, Dict, Optional
# Import logging
import logging

import sys
from pathlib import Path

# Setup paths to ensure 'src' is importable when running as a script
current_file = Path(__file__).resolve()
project_root = current_file.parent.parent.parent
if str(project_root) not in sys.path:
    sys.path.append(str(project_root))

# Import the RAG Pipeline
from src.generation.rag_pipeline import RAGPipeline

# ============================================================================
# SETUP LOGGING
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================================================
# DATA MODELS
# ============================================================================
class QueryRequest(BaseModel):
    """Request model for the query endpoint."""
    query: str
    top_k: Optional[int] = 3

class SourceMetadata(BaseModel):
    """Metadata for a source document chunk."""
    filename: Optional[str] = "Unknown"
    chunk_index: Optional[int] = 0

class SourceResult(BaseModel):
    """Result model for a single source chunk."""
    text: str
    score: float
    metadata: Dict
    chunk_id: str

class QueryResponse(BaseModel):
    """Response model for the query endpoint."""
    query: str
    answer: str
    sources: List[Dict]

# ============================================================================
# API APP INITIALIZATION
# ============================================================================
app = FastAPI(
    title="ML RAG System API",
    description="semantic search and question answering over local documents.",
    version="1.0.0"
)

# Initialize the pipeline once at startup
# This loads the embedding and LLM models into memory
logger.info("Starting up RAG System...")
pipeline = RAGPipeline()

@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "online", "message": "ML RAG System API is running."}

@app.post("/query", response_model=QueryResponse)
async def run_query(request: QueryRequest):
    """
    Execute a RAG query and return an answer.
    """
    logger.info(f"Received API query: {request.query}")
    
    try:
        # Run the pipeline
        result = pipeline.run(request.query, top_k=request.top_k)
        
        return QueryResponse(
            query=result['query'],
            answer=result['answer'],
            sources=result['sources']
        )
        
    except Exception as e:
        logger.error(f"API Error processing query: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error while processing query.")

# ============================================================================
# MAIN EXECUTION
# ============================================================================
if __name__ == "__main__":
    import uvicorn
    # Run the server using uvicorn
    # localhost:8000
    uvicorn.run(app, host="0.0.0.0", port=8000)
