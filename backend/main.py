"""
OpsAgent Backend - FastAPI Application
Autonomous Incident Response Agent for IT & Cloud Operations
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import os
from datetime import datetime
import logging

from utils.reasoning import ReasoningEngine
from utils.retrieval import RetrievalEngine
from utils.embedding import EmbeddingEngine

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="OpsAgent API",
    description="Autonomous Incident Response Agent",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize engines
reasoning_engine = ReasoningEngine()
retrieval_engine = RetrievalEngine()
embedding_engine = EmbeddingEngine()


# Request/Response Models
class IncidentQuery(BaseModel):
    query: str
    context: Optional[Dict[str, Any]] = None


class Recommendation(BaseModel):
    action: str
    pros: str
    cons: str
    confidence: Optional[float] = None


class AgentResponse(BaseModel):
    root_cause: str
    impact: str
    recommendations: List[Recommendation]
    confidence: float
    retrieved_sources: List[Dict[str, Any]]
    reasoning_steps: List[str]
    timestamp: str


class HealthResponse(BaseModel):
    status: str
    version: str
    timestamp: str


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        timestamp=datetime.utcnow().isoformat()
    )


@app.post("/analyze", response_model=AgentResponse)
async def analyze_incident(query: IncidentQuery):
    """
    Main endpoint for incident analysis
    Implements the agentic loop: retrieve → reason → respond
    """
    try:
        logger.info(f"Received incident query: {query.query}")
        
        # Step 1: Interpret problem
        reasoning_steps = []
        reasoning_steps.append(f"Step 1: Interpreting query - '{query.query[:100]}...'")
        
        # Step 2: Retrieve relevant data
        reasoning_steps.append("Step 2: Retrieving relevant documents and logs...")
        retrieved_docs = await retrieval_engine.retrieve(
            query=query.query,
            top_k=5
        )
        
        if not retrieved_docs:
            logger.warning("No relevant documents retrieved")
            retrieved_docs = [{"content": "No matching documents found in knowledge base", "source": "fallback"}]
        
        reasoning_steps.append(f"Step 3: Retrieved {len(retrieved_docs)} relevant documents")
        
        # Step 3: Plan investigation path
        reasoning_steps.append("Step 4: Planning investigation path...")
        
        # Step 4: Generate resolution plan using reasoning engine
        reasoning_steps.append("Step 5: Analyzing incident and generating recommendations...")
        
        analysis_result = await reasoning_engine.analyze(
            user_query=query.query,
            retrieved_context=retrieved_docs
        )
        
        reasoning_steps.append("Step 6: Analysis complete, formatting response...")
        
        # Format response
        response = AgentResponse(
            root_cause=analysis_result.get("root_cause", "Unable to determine root cause"),
            impact=analysis_result.get("impact", "Impact assessment unavailable"),
            recommendations=[
                Recommendation(
                    action=rec.get("action", ""),
                    pros=rec.get("pros", ""),
                    cons=rec.get("cons", ""),
                    confidence=rec.get("confidence", 0.0)
                )
                for rec in analysis_result.get("recommendations", [])
            ],
            confidence=analysis_result.get("confidence", 0.0),
            retrieved_sources=[
                {
                    "content": doc.get("content", "")[:200] + "...",
                    "source": doc.get("source", "unknown"),
                    "similarity": doc.get("similarity", 0.0)
                }
                for doc in retrieved_docs
            ],
            reasoning_steps=reasoning_steps,
            timestamp=datetime.utcnow().isoformat()
        )
        
        logger.info(f"Analysis complete with confidence: {response.confidence}")
        return response
        
    except Exception as e:
        logger.error(f"Error analyzing incident: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error processing incident analysis: {str(e)}"
        )


@app.get("/retrieve")
async def retrieve_documents(query: str, top_k: int = 5):
    """Direct retrieval endpoint for testing"""
    try:
        results = await retrieval_engine.retrieve(query=query, top_k=top_k)
        return {"query": query, "results": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/embed")
async def embed_text(text: str):
    """Embed text using retrieval embedding NIM"""
    try:
        embedding = await embedding_engine.embed(text)
        return {"text": text, "embedding_dim": len(embedding), "embedding": embedding[:10]}  # Return first 10 dims
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

