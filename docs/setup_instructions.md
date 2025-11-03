# OpsAgent Setup Instructions

Complete step-by-step guide to set up and deploy OpsAgent.

## Prerequisites

### Required Software

- **Python 3.11+**: [Download](https://www.python.org/downloads/)
- **Node.js 18+**: [Download](https://nodejs.org/)
- **Docker & Docker Compose** (optional): [Download](https://www.docker.com/)
- **Git**: [Download](https://git-scm.com/)

### Required Accounts

1. **NVIDIA API Key**: [Get from NVIDIA Build](https://build.nvidia.com)
2. **AWS Account**: [Sign up](https://aws.amazon.com/)
3. **GitHub Account** (for deployment)

## Local Development Setup

### Step 1: Clone Repository

```bash
git clone <your-repo-url>
cd opsagent
```

### Step 2: Backend Setup

```bash
cd backend

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp ../.env.example ../.env
# Edit .env with your NVIDIA API key

# Initialize vector store with sample data
python scripts/initialize_data.py

# Run backend server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend should be running at http://localhost:8000

### Step 3: Frontend Setup

Open a new terminal:

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local file
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# Run development server
npm run dev
```

Frontend should be running at http://localhost:3000

### Step 4: Verify Setup

1. Open http://localhost:3000
2. Enter a test query: "CPU utilization spiked 300%"
3. Click "Analyze Incident"
4. Verify results appear

## Docker Setup (Alternative)

### Step 1: Configure Environment

```bash
cp .env.example .env
# Edit .env with your credentials
```

### Step 2: Build and Run

```bash
docker-compose up --build
```

This will:
- Build backend and frontend containers
- Start both services
- Frontend: http://localhost:3000
- Backend: http://localhost:8000

## AWS Deployment

### Part 1: AWS SageMaker Setup

#### Step 1: Create IAM Role

1. Go to AWS IAM Console
2. Create role → SageMaker → Next
3. Attach policies:
   - AmazonSageMakerFullAccess
   - AmazonS3FullAccess
4. Name: `SageMakerExecutionRole`
5. Note the ARN

#### Step 2: Configure AWS Credentials

```bash
aws configure
# Enter your Access Key ID
# Enter your Secret Access Key
# Enter region (e.g., us-east-1)
```

#### Step 3: Deploy NIM Models to SageMaker

**Note**: NVIDIA NIM models need to be registered in SageMaker first. Check NVIDIA documentation for the exact process.

For now, use the direct NVIDIA API endpoints (which the code supports):

```bash
# Update .env
NVIDIA_NIM_REASONING_URL=https://integrate.api.nvidia.com/v1/models/llama-3.1-nemotron-nano-8b-v1/chat/completions
NVIDIA_NIM_RETRIEVAL_URL=https://integrate.api.nvidia.com/v1/models/nvidia/nv-embedqa-e5-v5/embeddings
```

If you have SageMaker endpoints:

```bash
cd backend
export SAGEMAKER_ROLE_ARN=arn:aws:iam::YOUR_ACCOUNT:role/SageMakerExecutionRole
python deploy_sagemaker.py
```

### Part 2: Backend Deployment (Elastic Beanstalk)

#### Step 1: Install EB CLI

```bash
pip install awsebcli
```

#### Step 2: Initialize EB

```bash
cd backend
eb init -p python-3.11 opsagent-backend --region us-east-1
```

#### Step 3: Create Environment

```bash
eb create opsagent-env
```

#### Step 4: Configure Environment Variables

```bash
eb setenv NVIDIA_NIM_REASONING_URL=your-url \
          NVIDIA_NIM_RETRIEVAL_URL=your-url \
          NVIDIA_API_KEY=your-key \
          AWS_REGION=us-east-1
```

#### Step 5: Deploy

```bash
eb deploy
```

#### Step 6: Get URL

```bash
eb status
# Note the CNAME URL
```

### Part 3: Frontend Deployment (Amplify)

#### Step 1: Install Amplify CLI

```bash
npm install -g @aws-amplify/cli
```

#### Step 2: Initialize Amplify

```bash
cd frontend
amplify init
```

#### Step 3: Add Hosting

```bash
amplify add hosting
# Choose: Hosting with Amplify Console
```

#### Step 4: Configure Environment

Update `next.config.js`:

```js
env: {
  NEXT_PUBLIC_API_URL: 'https://your-backend-url.elasticbeanstalk.com',
}
```

#### Step 5: Publish

```bash
amplify publish
```

## Testing

### Backend Tests

```bash
cd backend
pip install pytest
pytest tests/
```

### Manual Testing

1. **Health Check**:
   ```bash
   curl http://localhost:8000/health
   ```

2. **Analysis Endpoint**:
   ```bash
   curl -X POST http://localhost:8000/analyze \
     -H "Content-Type: application/json" \
     -d '{"query": "CPU utilization is high"}'
   ```

3. **Retrieval Endpoint**:
   ```bash
   curl "http://localhost:8000/retrieve?query=high%20CPU&top_k=3"
   ```

## Troubleshooting

### Backend Issues

**Problem**: Import errors
```bash
# Ensure you're in the backend directory
cd backend
# Reinstall dependencies
pip install -r requirements.txt
```

**Problem**: FAISS errors
```bash
# Install system dependencies (Linux)
sudo apt-get install libopenblas-dev
# Or use conda
conda install -c pytorch faiss-cpu
```

**Problem**: API connection errors
- Check `.env` file has correct NVIDIA API key
- Verify API endpoints are correct
- Check internet connection

### Frontend Issues

**Problem**: Cannot connect to backend
- Verify backend is running on port 8000
- Check `NEXT_PUBLIC_API_URL` in `.env.local`
- Check CORS settings in backend

**Problem**: Build errors
```bash
# Clear cache and reinstall
rm -rf .next node_modules
npm install
npm run dev
```

### Docker Issues

**Problem**: Containers won't start
```bash
# Check logs
docker-compose logs

# Rebuild from scratch
docker-compose down
docker-compose up --build --force-recreate
```

**Problem**: Port already in use
```bash
# Change ports in docker-compose.yml
ports:
  - "8001:8000"  # Use different port
```

## Production Checklist

- [ ] Environment variables configured
- [ ] NVIDIA API keys valid
- [ ] AWS credentials configured
- [ ] Vector store initialized
- [ ] Backend deployed and accessible
- [ ] Frontend deployed and accessible
- [ ] CORS configured for production domain
- [ ] API authentication enabled (if needed)
- [ ] Monitoring/logging set up
- [ ] Backup strategy for vector store

## Next Steps

1. **Add More Documents**: Update `backend/scripts/initialize_data.py` with your runbooks
2. **Customize UI**: Edit `frontend/src/components/` files
3. **Fine-tune Prompts**: Modify `backend/utils/reasoning.py`
4. **Add Integrations**: Connect to PagerDuty, Slack, etc.

## Support

For issues:
1. Check logs: `docker-compose logs` or backend/frontend logs
2. Verify environment variables
3. Test API endpoints directly
4. Open GitHub issue with error details

