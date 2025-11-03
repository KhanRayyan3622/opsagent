#!/bin/bash

# OpsAgent Backend Deployment Script
# Deploys to AWS Elastic Beanstalk

set -e

echo "🚀 Deploying OpsAgent Backend to AWS Elastic Beanstalk..."

# Check if EB CLI is installed
if ! command -v eb &> /dev/null; then
    echo "❌ AWS EB CLI not found. Installing..."
    pip install awsebcli
fi

# Check if .env file exists
if [ ! -f "../.env" ]; then
    echo "⚠️  Warning: .env file not found. Please create it from .env.example"
fi

# Initialize EB if not already done
if [ ! -d ".ebextensions" ]; then
    echo "📦 Initializing Elastic Beanstalk..."
    eb init -p python-3.11 opsagent-backend --region us-east-1
fi

# Create environment if it doesn't exist
if ! eb list | grep -q "opsagent-env"; then
    echo "🌍 Creating Elastic Beanstalk environment..."
    eb create opsagent-env
else
    echo "✅ Environment exists, deploying update..."
fi

# Set environment variables
echo "⚙️  Setting environment variables..."
eb setenv \
    NVIDIA_NIM_REASONING_URL="${NVIDIA_NIM_REASONING_URL:-https://integrate.api.nvidia.com/v1/models/llama-3.1-nemotron-nano-8b-v1/chat/completions}" \
    NVIDIA_NIM_RETRIEVAL_URL="${NVIDIA_NIM_RETRIEVAL_URL:-https://integrate.api.nvidia.com/v1/models/nvidia/nv-embedqa-e5-v5/embeddings}" \
    NVIDIA_API_KEY="${NVIDIA_API_KEY}" \
    AWS_REGION="${AWS_REGION:-us-east-1}"

# Deploy
echo "📤 Deploying application..."
eb deploy

# Get URL
echo "✅ Deployment complete!"
echo "🌐 Application URL:"
eb status | grep "CNAME"

