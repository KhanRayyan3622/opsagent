# OpsAgent Architecture

## System Overview

OpsAgent is a microservices-based AI agent system designed for autonomous incident response in cloud operations.

## Architecture Diagram

```mermaid
graph TB
    User[User] --> Frontend[Next.js Frontend]
    Frontend --> Backend[FastAPI Backend]
    Backend --> Reasoning[NVIDIA NIM Reasoning<br/>llama-3.1-nemotron-nano-8B]
    Backend --> Embedding[NVIDIA NIM Embedding<br/>nv-embedqa-e5-v5]
    Backend --> VectorDB[FAISS Vector Store]
    Backend --> S3[AWS S3<br/>Document Storage]
    Backend --> SageMaker[AWS SageMaker<br/>NIM Endpoints]
    VectorDB --> Embedding
    S3 --> VectorDB
    SageMaker --> Reasoning
    SageMaker --> Embedding
```

## Component Details

### Frontend (Next.js)

**Purpose**: User interface for incident reporting and result visualization

**Key Components**:
- `ChatBox`: Incident query input
- `ResultCard`: Display analysis results
- `SourcePanel`: Show retrieved documents and reasoning steps

**Technology Stack**:
- Next.js 14
- React 18
- Tailwind CSS
- Lucide Icons

**Features**:
- Real-time analysis updates
- Source document visualization
- Confidence scoring display
- Responsive design

### Backend (FastAPI)

**Purpose**: Orchestrates AI agent workflow

**Key Modules**:
- `main.py`: FastAPI application and routes
- `utils/reasoning.py`: NVIDIA NIM reasoning integration
- `utils/retrieval.py`: Vector search engine
- `utils/embedding.py`: Embedding generation

**API Endpoints**:
- `POST /analyze`: Main incident analysis endpoint
- `GET /retrieve`: Direct retrieval for testing
- `POST /embed`: Embed text endpoint
- `GET /health`: Health check

**Workflow**:
1. Receive incident query
2. Generate query embedding
3. Retrieve top-k similar documents
4. Send context + query to reasoning model
5. Parse and return structured response

### Retrieval System

**Vector Store**: FAISS (Facebook AI Similarity Search)

**Embedding Model**: NVIDIA nv-embedqa-e5-v5

**Document Storage**:
- In-memory FAISS index
- Pickled document metadata
- Optional: AWS S3 for document files

**Retrieval Process**:
1. Embed query using NVIDIA NIM
2. Search FAISS index (L2 distance)
3. Return top-k documents with similarity scores
4. Include source metadata and content snippets

### Reasoning System

**Model**: llama-3.1-nemotron-nano-8B-v1

**Input Format**:
- System prompt: Agent identity and instructions
- User prompt: Incident query + retrieved context
- Temperature: 0.3 (deterministic)
- Max tokens: 2000

**Output Format**:
```json
{
  "root_cause": "...",
  "impact": "...",
  "recommendations": [
    {"action": "...", "pros": "...", "cons": "...", "confidence": 0.0}
  ],
  "confidence": 0.0
}
```

**Fallback**: If NIM API unavailable, uses keyword-based fallback analysis

### Deployment Architecture

#### Local Development
- Backend: uvicorn (port 8000)
- Frontend: Next.js dev server (port 3000)
- Vector DB: Local FAISS files

#### Docker Deployment
- Multi-container setup via docker-compose
- Shared network for communication
- Volume mounts for data persistence

#### AWS Production
- **SageMaker**: Hosts NVIDIA NIM models
- **Elastic Beanstalk**: Backend deployment
- **Amplify**: Frontend hosting
- **S3**: Document storage
- **IAM**: Role-based access control

## Data Flow

### Incident Analysis Flow

```
1. User submits query
   ↓
2. Frontend sends POST /analyze
   ↓
3. Backend generates query embedding
   ↓
4. Vector search retrieves top-5 docs
   ↓
5. Backend formats prompt with context
   ↓
6. NVIDIA NIM reasoning generates analysis
   ↓
7. Backend parses JSON response
   ↓
8. Frontend displays results
```

### Document Ingestion Flow

```
1. Load documents from S3/local files
   ↓
2. Generate embeddings for each doc
   ↓
3. Add to FAISS index
   ↓
4. Store metadata in pickle file
   ↓
5. Index ready for retrieval
```

## Security Considerations

- API keys stored in environment variables
- No sensitive data in logs
- CORS configured for production
- Input validation on all endpoints
- AWS IAM roles for SageMaker access

## Scalability

### Horizontal Scaling
- Stateless backend (can run multiple instances)
- Vector DB can be replicated
- Load balancer for frontend

### Performance Optimizations
- FAISS for fast vector search
- Embedding caching (future)
- Async API calls
- Connection pooling

## Monitoring

### Metrics to Track
- API response times
- Retrieval accuracy (similarity scores)
- Reasoning confidence scores
- Error rates
- Vector DB size

### Logging
- Structured logging with Python logging
- Request/response logging
- Error tracking with stack traces

## Future Enhancements

- Multi-modal retrieval (logs + metrics)
- Real-time log streaming
- Integration with PagerDuty/Slack
- Automated remediation actions
- Fine-tuning on domain-specific data

