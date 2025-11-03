# OpsAgent Demo Script

## 20-Second Introduction

"OpsAgent is an autonomous AI incident response agent for IT and cloud operations. When an incident occurs, operators can simply describe the problem, and OpsAgent will automatically retrieve relevant documentation, analyze the root cause, and propose actionable solutions—all while showing its reasoning process for full transparency."

## Demo Flow (5 minutes)

### 1. Introduction (30 seconds)

**Say**: "Let me show you how OpsAgent handles a real-world incident."

**Show**: Application homepage with stats dashboard

**Highlights**:
- Clean, professional UI
- Cyber-ops aesthetic
- Stats showing readiness

### 2. Submit Incident Query (30 seconds)

**Say**: "Imagine we're seeing a CPU utilization spike. Let me submit this to OpsAgent."

**Action**: 
1. Click in the query box
2. Type: "CPU utilization on service A spiked 300% in the last hour — investigate."
3. Click "Analyze Incident"

**Show**: Loading animation

### 3. Agent Processing (30 seconds)

**Say**: "OpsAgent is now working autonomously. It's retrieving relevant runbooks and incident reports from our knowledge base, then using NVIDIA's reasoning model to analyze the situation."

**Show**: 
- Sidebar shows retrieved sources appearing
- Reasoning steps updating in real-time
- Progress indicators

**Key Points**:
- Emphasize autonomy
- Show retrieval happening
- Highlight explainability

### 4. Results Display (2 minutes)

**Say**: "Here's what OpsAgent found."

**Show Each Section**:

#### Root Cause (20 seconds)
- **Show**: Root cause card
- **Say**: "OpsAgent identified the likely root cause based on retrieved documentation."

#### Impact Assessment (20 seconds)
- **Show**: Impact card
- **Say**: "It assessed the potential operational impact."

#### Confidence Score (20 seconds)
- **Show**: Confidence meter
- **Say**: "It provides a confidence score so operators know how certain the analysis is."

#### Recommendations (60 seconds)
- **Show**: First recommendation expanded
- **Say**: "Here are three actionable recommendations, each with pros and cons."
- **Expand**: Each recommendation
- **Highlight**: 
  - Specific actions
  - Trade-offs (pros/cons)
  - Confidence per recommendation
- **Show**: "Apply Recommendation" button

### 5. Source Provenance (30 seconds)

**Say**: "One of OpsAgent's key features is explainability. Let's see where it got this information."

**Action**:
1. Show sidebar
2. Expand retrieved sources
3. Show similarity scores
4. Highlight reasoning steps

**Key Points**:
- Transparency
- Traceability
- Operators can verify sources

### 6. Architecture Overview (1 minute)

**Say**: "Let me show you how this works under the hood."

**Show**: Architecture diagram (from docs/architecture.md)

**Explain**:
1. "Frontend built with Next.js for the UI"
2. "Backend uses FastAPI to orchestrate the agent"
3. "NVIDIA NIM microservices handle reasoning and embeddings"
4. "Vector search retrieves relevant docs from our knowledge base"
5. "Everything runs on AWS SageMaker for production deployment"

### 7. Another Query (30 seconds)

**Say**: "Let me try another incident type."

**Action**: 
- Use example query: "Error logs showing 500 errors"
- Show different recommendations
- Highlight variety of incident types handled

## Closing Statement (30 seconds)

**Say**: "OpsAgent demonstrates how AI can augment operations teams by providing autonomous analysis, explainable reasoning, and actionable recommendations—reducing mean time to resolution and enabling faster incident response. The system is production-ready, deployable on AWS, and integrates seamlessly with existing operations workflows."

## Screenshots to Capture

1. **Homepage**: Full application view
2. **Query Input**: Incident query in chat box
3. **Loading State**: Agent processing
4. **Results View**: Full analysis with recommendations
5. **Source Panel**: Expanded retrieved documents
6. **Architecture Diagram**: System overview
7. **AWS Dashboard**: SageMaker endpoints (if deployed)
8. **API Documentation**: Swagger UI at /docs

## Recording Tips

- Use screen recording software (OBS, Loom, etc.)
- Speak clearly and pause between sections
- Highlight cursor movements
- Zoom in on key UI elements
- Show code/architecture when explaining tech stack

## Demo Variants

### Quick Demo (2 minutes)
- Skip architecture overview
- Show one query and results
- Focus on speed and accuracy

### Technical Deep Dive (10 minutes)
- Show code structure
- Explain vector search
- Demonstrate API endpoints
- Walk through deployment process

### Business Value Demo (5 minutes)
- Emphasize ROI (reduced downtime)
- Show cost savings
- Compare manual vs. automated response
- Demonstrate scalability

## Potential Issues & Responses

**Q: What if the API is slow?**
- A: "In production, this runs on AWS SageMaker with optimized endpoints. For the demo, we're using the direct NVIDIA API which may have rate limits."

**Q: How accurate is it?**
- A: "The system provides confidence scores and recommendations are based on retrieved documentation. Operators can review and approve before taking action."

**Q: What about edge cases?**
- A: "OpsAgent includes fallback mechanisms. If the API is unavailable, it uses keyword-based analysis. The system is designed for reliability."

**Q: Is this production-ready?**
- A: "Yes. The codebase includes Docker deployment, AWS integration, error handling, and is structured for production use."

## Key Messages to Emphasize

1. ✅ **Autonomous**: Works without constant human intervention
2. ✅ **Explainable**: Shows reasoning and sources
3. ✅ **Actionable**: Provides specific recommendations with trade-offs
4. ✅ **Production-Ready**: Deployable on AWS with proper architecture
5. ✅ **Novel**: Agentic AI for ops (less common than Q&A)
6. ✅ **Polished**: Complete with UI, docs, and deployment scripts

