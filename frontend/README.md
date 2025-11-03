# OpsAgent Frontend

Next.js frontend for OpsAgent - Autonomous Incident Response Agent

## Setup

### 1. Install Dependencies

```bash
npm install
```

### 2. Environment Variables

Create a `.env.local` file:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 3. Run Development Server

```bash
npm run dev
```

Visit [http://localhost:3000](http://localhost:3000)

### 4. Build for Production

```bash
npm run build
npm start
```

### 5. Run with Docker

```bash
docker build -t opsagent-frontend .
docker run -p 3000:3000 --env-file .env.local opsagent-frontend
```

## Features

- Chat-style incident reporting interface
- Real-time analysis results
- Source document visualization
- Agent reasoning steps display
- Responsive cyber-ops themed UI

