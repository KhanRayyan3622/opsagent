# OpsAgent: Autonomous Incident Response Agent

![OpsAgent](https://img.shields.io/badge/OpsAgent-AI%20Ops-blue)
![NVIDIA NIM](https://img.shields.io/badge/NVIDIA-NIM-green)
![AWS](https://img.shields.io/badge/AWS-SageMaker-orange)

**OpsAgent** is an autonomous AI-powered incident response agent for IT and cloud operations. It integrates NVIDIA's NIM microservices (reasoning + retrieval) with AWS SageMaker to provide intelligent, explainable incident diagnosis and resolution recommendations.

## 🎯 Overview

OpsAgent addresses the critical challenge of rapid incident response in cloud operations. It autonomously:

1. **Detects** incidents from user queries
2. **Retrieves** relevant documentation, logs, and runbooks
3. **Analyzes** root causes using AI reasoning
4. **Recommends** actionable solutions with pros/cons
5. **Explains** its reasoning process for transparency

## 🏗️ Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   Frontend  │─────▶│   Backend    │─────▶│  NVIDIA NIM │
│  (Next.js)  │      │  (FastAPI)   │      │ (Reasoning) │
└─────────────┘      └──────────────┘      └─────────────┘
                            │
                            ▼
                     ┌──────────────┐      ┌─────────────┐
                     │ Vector Store │◀─────│  NVIDIA NIM │
                     │   (FAISS)    │      │ (Embedding) │
                     └──────────────┘      └─────────────┘
                            │
                            ▼
                     ┌──────────────┐
                     │  AWS S3/Sage │
                     │    Maker     │
                     └──────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose (optional)
- NVIDIA API Key ([Get one here](https://build.nvidia.com))
- AWS Account (for deployment)

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd opsagent
```

### 2. Setup Environment

```bash
cp .env.example .env
# Edit .env with your NVIDIA API key and AWS credentials
```

### 3. Initialize Backend

```bash
cd backend
pip install -r requirements.txt

# Initialize vector store with sample data
python scripts/initialize_data.py

# Run backend
uvicorn main:app --reload
```

### 4. Setup Frontend

```bash
cd frontend
npm install
npm run dev
```

### 5. Access Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### 6. Docker Compose (Alternative)

```bash
docker-compose up --build
```

## 📦 Deployment

### AWS SageMaker Deployment

Deploy NVIDIA NIM models to SageMaker endpoints:

```bash
cd backend
python deploy_sagemaker.py
```

This will:
1. Create SageMaker models for reasoning and retrieval
2. Deploy endpoints for both models
3. Output endpoint URLs for configuration

### AWS Elastic Beanstalk (Backend)

```bash
cd backend
eb init -p python-3.11 opsagent-backend
eb create opsagent-env
eb deploy
```

### AWS Amplify (Frontend)

```bash
cd frontend
amplify init
amplify add hosting
amplify publish
```

## 🧪 Usage Example

### Submit an Incident Query

```
CPU utilization on service A spiked 300% in the last hour — investigate.
```

### Agent Workflow

1. **Retrieval**: Searches vector store for relevant runbooks, logs, incident reports
2. **Reasoning**: Uses llama-3-1-nemotron-nano-8B-v1 to analyze and diagnose
3. **Response**: Returns structured JSON with:
   - Root cause analysis
   - Impact assessment
   - 3 recommended actions (with pros/cons)
   - Confidence score
   - Retrieved sources
   - Reasoning steps

### Example Output

```json
{
  "root_cause": "High CPU utilization likely due to inefficient database queries or memory leaks",
  "impact": "Service response times may be significantly increased, affecting user experience",
  "recommendations": [
    {
      "action": "Scale up resources (add instances/containers)",
      "pros": "Quick mitigation of resource pressure",
      "cons": "Increased costs, may not address root cause",
      "confidence": 70.0
    },
    ...
  ],
  "confidence": 75.0,
  "retrieved_sources": [...],
  "reasoning_steps": [...]
}
```

## 🔧 Configuration

### NVIDIA NIM Endpoints

Configure in `.env`:

```env
NVIDIA_NIM_REASONING_URL=<your_sagemaker_reasoning_endpoint_or_nvidia_integrate_url>
NVIDIA_NIM_RETRIEVAL_URL=<your_sagemaker_retrieval_endpoint_or_nvidia_integrate_url>
NVIDIA_API_KEY=your-key-here
```

### AWS Configuration

```env
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
SAGEMAKER_ROLE_ARN=arn:aws:iam::account:role/SageMakerRole
S3_BUCKET=opsagent-logs-runbooks
S3_PREFIX=
```

## 📚 Project Structure

```
opsagent/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── deploy_sagemaker.py     # SageMaker deployment script
│   ├── utils/
│   │   ├── reasoning.py        # NVIDIA NIM reasoning integration
│   │   ├── retrieval.py        # Vector search and retrieval
│   │   └── embedding.py        # NVIDIA NIM embedding integration
│   ├── scripts/
│   │   └── initialize_data.py  # Initialize vector store
│   └── tests/
│       └── test_opsagent.py
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   └── index.jsx       # Main page
│   │   ├── components/
│   │   │   ├── ChatBox.jsx
│   │   │   ├── ResultCard.jsx
│   │   │   └── SourcePanel.jsx
│   │   └── styles/
│   │       └── globals.css
│   ├── package.json
│   └── Dockerfile
├── docs/
│   ├── architecture.md
│   ├── setup_instructions.md
│   └── demo_script.md
├── docker-compose.yml
└── README.md
```

## 🧠 How It Works

### Agentic Loop

1. **Interpret**: Parse user incident query
2. **Retrieve**: Vector search for relevant docs (runbooks, logs, incidents)
3. **Plan**: Agent plans investigation path
4. **Reason**: NVIDIA NIM analyzes context and generates diagnosis
5. **Respond**: Structured output with recommendations

### Retrieval System

- Uses FAISS for fast vector similarity search
- Embeddings generated via NVIDIA Retrieval Embedding NIM
- Stores runbooks, incident reports, error docs, metrics guides

### Reasoning System

- llama-3-1-nemotron-nano-8B-v1 for analysis
- Structured JSON output with root cause, impact, recommendations
- Confidence scoring for recommendations

## 🎨 Features

- ✅ **Autonomous Analysis**: AI-driven incident diagnosis
- ✅ **Explainable AI**: Shows reasoning steps and sources
- ✅ **Vector Retrieval**: Semantic search over knowledge base
- ✅ **Structured Output**: JSON format with recommendations
- ✅ **Modern UI**: Cyber-ops themed interface with Tailwind CSS
- ✅ **Source Provenance**: Tracks where information came from
- ✅ **AWS Integration**: Ready for SageMaker deployment
- ✅ **Docker Support**: Easy local deployment

## 📊 Judging Criteria Alignment

- **Technical Complexity**: ✅ NVIDIA NIM + AWS SageMaker + Vector DB
- **Design & UX**: ✅ Clean UI with explainability features
- **Impact**: ✅ Reduces downtime, automates ops workflows
- **Innovation**: ✅ Agentic AI for ops (less common than Q&A)
- **Polish**: ✅ Architecture diagrams, docs, demo script

## 🔒 Security Notes

- Never commit `.env` files
- Use AWS IAM roles for SageMaker
- Implement API authentication for production
- Validate all user inputs

## 🤝 Contributing

This is a hackathon project. For improvements:

1. Fork the repository
2. Create a feature branch
3. Make changes
4. Submit a pull request

## 📄 License

MIT License - See LICENSE file

## 🙏 Acknowledgments

- NVIDIA for NIM microservices
- AWS for SageMaker infrastructure
- FastAPI and Next.js communities

## 📞 Support

For issues or questions, open a GitHub issue or contact the team.

---

**Built for NVIDIA AWS Hackathon 2024**

