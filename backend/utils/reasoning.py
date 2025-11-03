"""
Reasoning Engine - Integrates with NVIDIA NIM llama-3-1-nemotron-nano-8B-v1
"""

import os
import requests
import json
import logging
from typing import List, Dict, Any
import re

logger = logging.getLogger(__name__)


class ReasoningEngine:
    """Handles reasoning tasks using NVIDIA NIM reasoning microservice"""
    
    def __init__(self):
        self.nim_url = os.getenv(
            "NVIDIA_NIM_REASONING_URL",
            "https://integrate.api.nvidia.com/v1/models/llama-3.1-nemotron-nano-8b-v1/chat/completions"
        )
        self.api_key = os.getenv("NVIDIA_API_KEY", "nvapi-your-key-here")
        self.max_retries = 3
        self.timeout = 60
        
    def _build_prompt(self, user_query: str, retrieved_context: List[Dict[str, Any]]) -> str:
        """Build prompt for reasoning model"""
        
        context_str = "\n\n".join([
            f"Source: {doc.get('source', 'unknown')}\nContent: {doc.get('content', '')[:500]}"
            for doc in retrieved_context[:5]
        ])
        
        prompt = f"""You are OpsAgent, an autonomous incident response assistant for IT and cloud operations.

Context from knowledge base:
{context_str}

User Incident Report:
{user_query}

Task:
Analyze this incident systematically:
1. Diagnose the issue based on the retrieved context and user report
2. Explain your reasoning process
3. Identify the most likely root cause
4. Assess the potential impact
5. Propose exactly 3 possible resolution actions, each with pros and cons
6. Provide a confidence score (0-100)

Output your response as a JSON object with this exact structure:
{{
  "root_cause": "Brief description of the most likely root cause",
  "impact": "Description of potential impact on operations",
  "recommendations": [
    {{
      "action": "Specific action to take",
      "pros": "Advantages of this action",
      "cons": "Disadvantages or risks",
      "confidence": 75.0
    }},
    {{
      "action": "Alternative action",
      "pros": "Advantages",
      "cons": "Disadvantages",
      "confidence": 60.0
    }},
    {{
      "action": "Third option",
      "pros": "Advantages",
      "cons": "Disadvantages",
      "confidence": 50.0
    }}
  ],
  "confidence": 75.0
}}

IMPORTANT: Return ONLY valid JSON, no additional text before or after."""
        
        return prompt
    
    async def analyze(
        self, 
        user_query: str, 
        retrieved_context: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Analyze incident using reasoning model
        Returns structured analysis result
        """
        try:
            prompt = self._build_prompt(user_query, retrieved_context)
            
            # Prepare NIM API request
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": "llama-3.1-nemotron-nano-8b-v1",
                "messages": [
                    {
                        "role": "system",
                        "content": "You are OpsAgent, a professional IT operations incident response assistant. Always respond with valid JSON only."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0.3,
                "max_tokens": 2000,
                "top_p": 0.9
            }
            
            logger.info(f"Sending request to NIM reasoning service: {self.nim_url}")
            
            response = requests.post(
                self.nim_url,
                headers=headers,
                json=payload,
                timeout=self.timeout
            )
            
            if response.status_code != 200:
                logger.error(f"NIM API error: {response.status_code} - {response.text}")
                return self._fallback_analysis(user_query, retrieved_context)
            
            result = response.json()
            
            # Extract content from response
            content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
            
            if not content:
                logger.warning("Empty response from NIM API")
                return self._fallback_analysis(user_query, retrieved_context)
            
            # Parse JSON from response
            analysis = self._parse_json_response(content)
            
            logger.info(f"Successfully analyzed incident with confidence: {analysis.get('confidence', 0)}")
            return analysis
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Request error: {str(e)}")
            return self._fallback_analysis(user_query, retrieved_context)
        except Exception as e:
            logger.error(f"Error in reasoning: {str(e)}", exc_info=True)
            return self._fallback_analysis(user_query, retrieved_context)
    
    def _parse_json_response(self, content: str) -> Dict[str, Any]:
        """Extract JSON from model response"""
        try:
            # Try to find JSON block
            json_match = re.search(r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}', content, re.DOTALL)
            if json_match:
                json_str = json_match.group(0)
                return json.loads(json_str)
            
            # If no JSON found, try parsing entire content
            return json.loads(content)
            
        except json.JSONDecodeError:
            logger.warning("Failed to parse JSON, generating fallback")
            return self._generate_fallback_json(content)
    
    def _generate_fallback_json(self, content: str) -> Dict[str, Any]:
        """Generate structured response from unstructured text"""
        return {
            "root_cause": "Unable to parse structured response from model. Analysis may be incomplete.",
            "impact": "Requires manual review.",
            "recommendations": [
                {
                    "action": "Review incident logs manually",
                    "pros": "Direct inspection ensures accuracy",
                    "cons": "Time-consuming",
                    "confidence": 50.0
                },
                {
                    "action": "Consult operations team",
                    "pros": "Leverages team expertise",
                    "cons": "Delays resolution",
                    "confidence": 60.0
                },
                {
                    "action": "Check system metrics dashboard",
                    "pros": "Provides real-time data",
                    "cons": "May not show root cause",
                    "confidence": 40.0
                }
            ],
            "confidence": 40.0
        }
    
    def _fallback_analysis(
        self, 
        user_query: str, 
        retrieved_context: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Fallback analysis when NIM API is unavailable"""
        logger.info("Using fallback analysis")
        
        # Simple keyword-based analysis
        query_lower = user_query.lower()
        
        root_cause = "Service degradation detected"
        impact = "Potential service disruption affecting users"
        
        if "cpu" in query_lower or "utilization" in query_lower:
            root_cause = "High CPU utilization causing performance degradation"
            impact = "Service response times may be significantly increased"
        elif "error" in query_lower or "log" in query_lower:
            root_cause = "Error rate spike indicating potential service failure"
            impact = "Some requests may be failing, affecting user experience"
        elif "memory" in query_lower or "ram" in query_lower:
            root_cause = "Memory pressure causing system instability"
            impact = "Service may experience crashes or restarts"
        
        return {
            "root_cause": root_cause,
            "impact": impact,
            "recommendations": [
                {
                    "action": "Scale up resources (add instances/containers)",
                    "pros": "Quick mitigation of resource pressure",
                    "cons": "Increased costs, may not address root cause",
                    "confidence": 70.0
                },
                {
                    "action": "Restart affected service",
                    "pros": "Clears potential memory leaks or stuck processes",
                    "cons": "Causes brief downtime, may not fix underlying issue",
                    "confidence": 60.0
                },
                {
                    "action": "Investigate logs and metrics for root cause",
                    "pros": "Identifies underlying problem for permanent fix",
                    "cons": "Time-consuming, requires expertise",
                    "confidence": 80.0
                }
            ],
            "confidence": 65.0
        }

