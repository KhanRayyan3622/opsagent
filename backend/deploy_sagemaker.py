"""
AWS SageMaker Deployment Script
Deploys NVIDIA NIM microservices to SageMaker endpoints
"""

import boto3
import json
import time
import os
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

# AWS Configuration
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
SAGEMAKER_ROLE_ARN = os.getenv("SAGEMAKER_ROLE_ARN", "")

# NVIDIA NIM Model IDs (these need to be registered in SageMaker)
REASONING_MODEL_ID = "llama-3.1-nemotron-nano-8b-v1"
RETRIEVAL_MODEL_ID = "nvidia/nv-embedqa-e5-v5"


class SageMakerDeployer:
    """Deploy NVIDIA NIM models to SageMaker endpoints"""
    
    def __init__(self):
        self.sagemaker = boto3.client('sagemaker', region_name=AWS_REGION)
        self.endpoints = {}
    
    def create_endpoint_config(
        self,
        model_name: str,
        instance_type: str = "ml.g5.xlarge"
    ) -> str:
        """Create SageMaker endpoint configuration"""
        config_name = f"{model_name}-config-{int(time.time())}"
        
        config = {
            "EndpointConfigName": config_name,
            "ProductionVariants": [
                {
                    "VariantName": "default",
                    "ModelName": model_name,
                    "InstanceType": instance_type,
                    "InitialInstanceCount": 1,
                    "InitialVariantWeight": 1
                }
            ]
        }
        
        try:
            self.sagemaker.create_endpoint_config(**config)
            logger.info(f"Created endpoint config: {config_name}")
            return config_name
        except Exception as e:
            logger.error(f"Error creating endpoint config: {str(e)}")
            raise
    
    def create_model(
        self,
        model_name: str,
        model_image_uri: str,
        model_data_uri: Optional[str] = None
    ) -> str:
        """Create SageMaker model"""
        
        model_config = {
            "ModelName": model_name,
            "PrimaryContainer": {
                "Image": model_image_uri,
                "ModelDataUrl": model_data_uri
            },
            "ExecutionRoleArn": SAGEMAKER_ROLE_ARN
        }
        
        try:
            response = self.sagemaker.create_model(**model_config)
            logger.info(f"Created model: {model_name}")
            return model_name
        except Exception as e:
            logger.error(f"Error creating model: {str(e)}")
            raise
    
    def create_endpoint(
        self,
        endpoint_name: str,
        config_name: str
    ) -> str:
        """Create SageMaker endpoint"""
        
        endpoint_config = {
            "EndpointName": endpoint_name,
            "EndpointConfigName": config_name
        }
        
        try:
            response = self.sagemaker.create_endpoint(**endpoint_config)
            logger.info(f"Created endpoint: {endpoint_name}")
            return endpoint_name
        except Exception as e:
            logger.error(f"Error creating endpoint: {str(e)}")
            raise
    
    def wait_for_endpoint(self, endpoint_name: str, timeout: int = 3600):
        """Wait for endpoint to be in service"""
        logger.info(f"Waiting for endpoint {endpoint_name} to be ready...")
        
        start_time = time.time()
        while True:
            response = self.sagemaker.describe_endpoint(EndpointName=endpoint_name)
            status = response["EndpointStatus"]
            
            if status == "InService":
                logger.info(f"Endpoint {endpoint_name} is ready!")
                return True
            elif status == "Failed":
                logger.error(f"Endpoint {endpoint_name} failed to deploy")
                return False
            
            if time.time() - start_time > timeout:
                logger.error(f"Timeout waiting for endpoint {endpoint_name}")
                return False
            
            logger.info(f"Endpoint status: {status}, waiting...")
            time.sleep(30)
    
    def deploy_reasoning_model(self) -> Dict[str, Any]:
        """Deploy reasoning NIM model to SageMaker"""
        logger.info("Deploying reasoning model...")
        
        model_name = f"opsagent-reasoning-{int(time.time())}"
        endpoint_name = f"opsagent-reasoning-endpoint-{int(time.time())}"
        
        # For NVIDIA NIM, we would use NVIDIA's SageMaker integration
        # This is a placeholder - actual implementation depends on NVIDIA's SageMaker solution
        model_image_uri = f"nvcr.io/nvidia/nim/{REASONING_MODEL_ID}:latest"
        
        try:
            # Create model
            self.create_model(model_name, model_image_uri)
            
            # Create endpoint config
            config_name = self.create_endpoint_config(model_name)
            
            # Create endpoint
            self.create_endpoint(endpoint_name, config_name)
            
            # Wait for deployment
            self.wait_for_endpoint(endpoint_name)
            
            return {
                "model_name": model_name,
                "endpoint_name": endpoint_name,
                "status": "deployed"
            }
            
        except Exception as e:
            logger.error(f"Error deploying reasoning model: {str(e)}")
            raise
    
    def deploy_retrieval_model(self) -> Dict[str, Any]:
        """Deploy retrieval embedding NIM model to SageMaker"""
        logger.info("Deploying retrieval model...")
        
        model_name = f"opsagent-retrieval-{int(time.time())}"
        endpoint_name = f"opsagent-retrieval-endpoint-{int(time.time())}"
        
        model_image_uri = f"nvcr.io/nvidia/nim/{RETRIEVAL_MODEL_ID}:latest"
        
        try:
            # Create model
            self.create_model(model_name, model_image_uri)
            
            # Create endpoint config
            config_name = self.create_endpoint_config(model_name)
            
            # Create endpoint
            self.create_endpoint(endpoint_name, config_name)
            
            # Wait for deployment
            self.wait_for_endpoint(endpoint_name)
            
            return {
                "model_name": model_name,
                "endpoint_name": endpoint_name,
                "status": "deployed"
            }
            
        except Exception as e:
            logger.error(f"Error deploying retrieval model: {str(e)}")
            raise


def main():
    """Main deployment function"""
    logger.info("Starting SageMaker deployment...")
    
    deployer = SageMakerDeployer()
    
    try:
        # Deploy both models
        reasoning_result = deployer.deploy_reasoning_model()
        retrieval_result = deployer.deploy_retrieval_model()
        
        print("\n" + "="*50)
        print("Deployment Summary")
        print("="*50)
        print(f"Reasoning Endpoint: {reasoning_result['endpoint_name']}")
        print(f"Retrieval Endpoint: {retrieval_result['endpoint_name']}")
        print("\nUpdate your .env file with these endpoint URLs:")
        print(f"NVIDIA_NIM_REASONING_URL=https://runtime.sagemaker.{AWS_REGION}.amazonaws.com/endpoints/{reasoning_result['endpoint_name']}/invocations")
        print(f"NVIDIA_NIM_RETRIEVAL_URL=https://runtime.sagemaker.{AWS_REGION}.amazonaws.com/endpoints/{retrieval_result['endpoint_name']}/invocations")
        print("="*50)
        
    except Exception as e:
        logger.error(f"Deployment failed: {str(e)}")
        raise


if __name__ == "__main__":
    main()

