"""
Retrieval Engine - Vector search and document retrieval
"""

import os
import logging
from typing import List, Dict, Any, Optional
import faiss
import numpy as np
import pickle
from pathlib import Path

from utils.embedding import EmbeddingEngine

logger = logging.getLogger(__name__)


class RetrievalEngine:
    """Handles document retrieval using vector search"""
    
    def __init__(self):
        self.embedding_engine = EmbeddingEngine()
        self.index: Optional[faiss.Index] = None
        self.documents: List[Dict[str, Any]] = []
        self.index_path = "data/vector_index.faiss"
        self.documents_path = "data/documents.pkl"
        self.embedding_dim = 1024  # Default for NVIDIA embedding models
        
        # Load or initialize index
        self._initialize_index()
        self._load_documents()
    
    def _initialize_index(self):
        """Initialize or load FAISS index"""
        try:
            if os.path.exists(self.index_path):
                logger.info(f"Loading existing index from {self.index_path}")
                self.index = faiss.read_index(self.index_path)
                self.embedding_dim = self.index.d
            else:
                logger.info("Creating new FAISS index")
                # Create L2 distance index
                self.index = faiss.IndexFlatL2(self.embedding_dim)
                
                # Ensure directory exists
                os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
        except Exception as e:
            logger.error(f"Error initializing index: {str(e)}")
            self.index = faiss.IndexFlatL2(self.embedding_dim)
    
    def _load_documents(self):
        """Load document store"""
        try:
            if os.path.exists(self.documents_path):
                with open(self.documents_path, 'rb') as f:
                    self.documents = pickle.load(f)
                logger.info(f"Loaded {len(self.documents)} documents")
            else:
                logger.info("No existing documents found, initializing empty store")
                self.documents = []
        except Exception as e:
            logger.error(f"Error loading documents: {str(e)}")
            self.documents = []
    
    def _save_index(self):
        """Save FAISS index to disk"""
        try:
            os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
            faiss.write_index(self.index, self.index_path)
            logger.info(f"Saved index to {self.index_path}")
        except Exception as e:
            logger.error(f"Error saving index: {str(e)}")
    
    def _save_documents(self):
        """Save document store to disk"""
        try:
            os.makedirs(os.path.dirname(self.documents_path), exist_ok=True)
            with open(self.documents_path, 'wb') as f:
                pickle.dump(self.documents, f)
            logger.info(f"Saved {len(self.documents)} documents")
        except Exception as e:
            logger.error(f"Error saving documents: {str(e)}")
    
    async def add_document(self, content: str, source: str, metadata: Optional[Dict[str, Any]] = None):
        """Add a document to the vector store"""
        try:
            # Generate embedding
            embedding = await self.embedding_engine.embed(content)
            embedding_array = np.array([embedding], dtype=np.float32)
            
            # Normalize for cosine similarity (optional, for L2 it's fine)
            # faiss.normalize_L2(embedding_array)
            
            # Add to index
            if self.index.ntotal == 0:
                # First document - ensure dimension matches
                if len(embedding) != self.embedding_dim:
                    logger.warning(f"Dimension mismatch: {len(embedding)} vs {self.embedding_dim}")
                    # Resize index if needed
                    self.index = faiss.IndexFlatL2(len(embedding))
                    self.embedding_dim = len(embedding)
            
            self.index.add(embedding_array)
            
            # Store document metadata
            doc_id = len(self.documents)
            self.documents.append({
                "id": doc_id,
                "content": content,
                "source": source,
                "metadata": metadata or {}
            })
            
            # Save periodically (or after each add in production)
            self._save_index()
            self._save_documents()
            
            logger.info(f"Added document {doc_id} from source: {source}")
            
        except Exception as e:
            logger.error(f"Error adding document: {str(e)}", exc_info=True)
    
    async def retrieve(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Retrieve top-k most similar documents
        Returns list of documents with similarity scores
        """
        try:
            if self.index.ntotal == 0:
                logger.warning("Index is empty, returning empty results")
                return []
            
            # Generate query embedding
            query_embedding = await self.embedding_engine.embed(query)
            query_vector = np.array([query_embedding], dtype=np.float32)
            
            # Search
            k = min(top_k, self.index.ntotal)
            distances, indices = self.index.search(query_vector, k)
            
            # Format results
            results = []
            for i, (distance, idx) in enumerate(zip(distances[0], indices[0])):
                if idx < len(self.documents):
                    doc = self.documents[idx].copy()
                    # Convert L2 distance to similarity (lower distance = higher similarity)
                    # Using inverse of normalized distance as similarity score
                    similarity = 1.0 / (1.0 + distance)
                    doc["similarity"] = float(similarity)
                    doc["distance"] = float(distance)
                    results.append(doc)
            
            logger.info(f"Retrieved {len(results)} documents for query")
            return results
            
        except Exception as e:
            logger.error(f"Error retrieving documents: {str(e)}", exc_info=True)
            return []
    
    async def bulk_add_documents(self, documents: List[Dict[str, Any]]):
        """Add multiple documents efficiently"""
        logger.info(f"Bulk adding {len(documents)} documents")
        for doc in documents:
            await self.add_document(
                content=doc.get("content", ""),
                source=doc.get("source", "unknown"),
                metadata=doc.get("metadata", {})
            )

