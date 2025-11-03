"""
Test suite for OpsAgent
"""

import pytest
import asyncio
from utils.retrieval import RetrievalEngine
from utils.embedding import EmbeddingEngine
from utils.reasoning import ReasoningEngine


@pytest.mark.asyncio
async def test_retrieval():
    """Test document retrieval"""
    engine = RetrievalEngine()
    
    # Add a test document
    await engine.add_document(
        content="CPU utilization is high. Check logs and scale up.",
        source="test_doc.md"
    )
    
    # Retrieve
    results = await engine.retrieve("high CPU", top_k=1)
    
    assert len(results) > 0
    assert results[0]["source"] == "test_doc.md"


@pytest.mark.asyncio
async def test_embedding():
    """Test embedding generation"""
    engine = EmbeddingEngine()
    
    embedding = await engine.embed("test query")
    
    assert isinstance(embedding, list)
    assert len(embedding) > 0
    assert all(isinstance(x, (int, float)) for x in embedding)


def test_reasoning_fallback():
    """Test reasoning fallback (doesn't require API)"""
    engine = ReasoningEngine()
    
    result = engine._fallback_analysis(
        "CPU usage is high",
        [{"content": "test", "source": "test.md"}]
    )
    
    assert "root_cause" in result
    assert "recommendations" in result
    assert len(result["recommendations"]) == 3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

