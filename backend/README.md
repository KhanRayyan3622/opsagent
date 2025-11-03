# OpsAgent Backend

FastAPI backend for OpsAgent - Autonomous Incident Response Agent

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Variables

Create a `.env` file:

```env
NVIDIA_NIM_REASONING_URL=https://integrate.api.nvidia.com/v1/models/llama-3.1-nemotron-nano-8b-v1/chat/completions
NVIDIA_NIM_RETRIEVAL_URL=https://integrate.api.nvidia.com/v1/models/nvidia/nv-embedqa-e5-v5/embeddings
NVIDIA_API_KEY=your-nvidia-api-key
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret
S3_BUCKET=opsagent-logs-runbooks
S3_PREFIX=
```

### 3. Initialize Vector Store (Local + Optional S3 Ingestion)

The vector store will be automatically created on first run. To pre-populate with sample data:

```bash
python scripts/initialize_data.py

# To ingest from S3 as well, set environment variables first:
# export S3_BUCKET=opsagent-logs-runbooks
# export S3_PREFIX=runbooks/
# python scripts/initialize_data.py
```

### 4. Run Locally

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Run with Docker

```bash
docker build -t opsagent-backend .
docker run -p 8000:8000 --env-file .env opsagent-backend
```

## API Endpoints

- `GET /health` - Health check
- `POST /analyze` - Main incident analysis endpoint
- `GET /retrieve` - Direct retrieval endpoint
- `POST /embed` - Embed text endpoint

## Deployment to AWS SageMaker

```bash
python deploy_sagemaker.py
```

Ensure AWS credentials are configured and SAGEMAKER_ROLE_ARN is set.

