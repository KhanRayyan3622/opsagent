"""
Embedding Engine - Integrates with NVIDIA Retrieval Embedding NIM
"""

import os
import requests
import logging
from typing import List

logger = logging.getLogger(__name__)


class EmbeddingEngine:
    """Handles text embeddings using NVIDIA Retrieval Embedding NIM"""
    
    def __init__(self):
        self.nim_url = os.getenv(
            "NVIDIA_NIM_RETRIEVAL_URL",
            "https://integrate.api.nvidia.com/v1/models/nvidia/nv-embedqa-e5-v5/embeddings"
        )
        self.api_key = os.getenv("NVIDIA_API_KEY", "nvapi-your-key-here")
        self.timeout = 30
        self.fallback_dim = 1024
        
    async def embed(self, text: str) -> List[float]:
        """
        Generate embedding for text using NVIDIA NIM
        Returns embedding vector
        """
        try:
            if not text or not text.strip():
                logger.warning("Empty text provided for embedding")
                return self._get_zero_embedding()
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "input": text,
                "model": "nvidia/nv-embedqa-e5-v5",
                "encoding_format": "float"
            }
            
            logger.debug(f"Requesting embedding for text: {text[:50]}...")
            
            response = requests.post(
                self.nim_url,
                headers=headers,
                json=payload,
                timeout=self.timeout
            )
            
            if response.status_code != 200:
                logger.error(f"Embedding API error: {response.status_code} - {response.text}")
                return self._fallback_embed(text)
            
            result = response.json()
            
            # Extract embedding from response
            embedding_data = result.get("data", [])
            if embedding_data:
                embedding = embedding_data[0].get("embedding", [])
                if embedding:
                    logger.debug(f"Generated embedding of dimension {len(embedding)}")
                    return embedding
            
            logger.warning("Empty embedding response")
            return self._fallback_embed(text)
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Request error in embedding: {str(e)}")
            return self._fallback_embed(text)
        except Exception as e:
            logger.error(f"Error generating embedding: {str(e)}", exc_info=True)
            return self._fallback_embed(text)
    
    def _fallback_embed(self, text: str) -> List[float]:
        """
        Fallback embedding using simple hash-based approach
        This ensures the system works even if NIM API is unavailable
        """
        import hashlib
        
        # Simple hash-based embedding (not semantic, but consistent)
        hash_obj = hashlib.sha256(text.encode())
        hash_bytes = hash_obj.digest()
        
        # Convert to float array (1024 dim)
        embedding = []
        for i in range(self.fallback_dim):
            byte_idx = i % len(hash_bytes)
            # Normalize to [-1, 1]
            val = (hash_bytes[byte_idx] / 255.0) * 2 - 1
            embedding.append(val)
        
        logger.info("Using fallback embedding")
        return embedding
    
    def _get_zero_embedding(self) -> List[float]:
        """Return zero vector embedding"""
        return [0.0] * self.fallback_dim
    
    async def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts"""
        embeddings = []
        for text in texts:
            embedding = await self.embed(text)
            embeddings.append(embedding)
        return embeddings

