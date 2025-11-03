import { useState, useEffect } from 'react'
import Head from 'next/head'
import ChatBox from '../components/ChatBox'
import ResultCard from '../components/ResultCard'
import SourcePanel from '../components/SourcePanel'
import { Activity, Zap, Shield, TrendingUp } from 'lucide-react'

export default function Home() {
  const [analysisResult, setAnalysisResult] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const [sidebarOpen, setSidebarOpen] = useState(true)

  const handleAnalyze = async (query) => {
    setIsLoading(true)
    setAnalysisResult(null)

    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'
      const response = await fetch(`${apiUrl}/analyze`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query }),
      })

      if (!response.ok) {
        throw new Error('Analysis failed')
      }

      const data = await response.json()
      setAnalysisResult(data)
    } catch (error) {
      console.error('Error:', error)
      // Show fallback result for demo
      setAnalysisResult({
        root_cause: "Analysis service unavailable. Please check backend connection.",
        impact: "Unable to assess impact without analysis service.",
        recommendations: [
          {
            action: "Check backend service status",
            pros: "Verifies system availability",
            cons: "Manual troubleshooting required",
            confidence: 50.0
          }
        ],
        confidence: 50.0,
        retrieved_sources: [],
        reasoning_steps: ["Error connecting to backend"]
      })
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-cyber-dark text-gray-100">
      <Head>
        <title>OpsAgent - Autonomous Incident Response</title>
        <meta name="description" content="AI-powered incident response agent for IT operations" />
        <link rel="icon" href="/favicon.ico" />
      </Head>

      {/* Header */}
      <header className="border-b border-cyber-gray bg-black bg-opacity-50">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <Shield className="w-8 h-8 text-cyber-blue" />
            <div>
              <h1 className="text-2xl font-bold text-cyber-blue">OpsAgent</h1>
              <p className="text-sm text-gray-400">Autonomous Incident Response</p>
            </div>
          </div>
          <button
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="px-4 py-2 bg-cyber-gray hover:bg-cyber-purple rounded-lg transition"
          >
            {sidebarOpen ? 'Hide' : 'Show'} Sources
          </button>
        </div>
      </header>

      <div className="container mx-auto px-4 py-8 flex gap-6">
        {/* Main Content */}
        <div className={`flex-1 transition-all ${sidebarOpen ? 'mr-80' : ''}`}>
          {/* Stats Cards */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
            <div className="bg-cyber-gray rounded-lg p-4 border border-cyber-purple">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-gray-400 text-sm">Incidents Analyzed</p>
                  <p className="text-2xl font-bold text-cyber-blue">0</p>
                </div>
                <Activity className="w-8 h-8 text-cyber-blue" />
              </div>
            </div>
            <div className="bg-cyber-gray rounded-lg p-4 border border-cyber-purple">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-gray-400 text-sm">Avg Response Time</p>
                  <p className="text-2xl font-bold text-cyber-green">~3s</p>
                </div>
                <Zap className="w-8 h-8 text-cyber-green" />
              </div>
            </div>
            <div className="bg-cyber-gray rounded-lg p-4 border border-cyber-purple">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-gray-400 text-sm">Success Rate</p>
                  <p className="text-2xl font-bold text-cyber-green">95%</p>
                </div>
                <TrendingUp className="w-8 h-8 text-cyber-green" />
              </div>
            </div>
          </div>

          {/* Chat Interface */}
          <div className="bg-cyber-gray rounded-lg border border-cyber-purple p-6 mb-6">
            <ChatBox onAnalyze={handleAnalyze} isLoading={isLoading} />
          </div>

          {/* Results */}
          {analysisResult && (
            <ResultCard result={analysisResult} />
          )}

          {/* Empty State */}
          {!analysisResult && !isLoading && (
            <div className="bg-cyber-gray rounded-lg border border-cyber-purple p-12 text-center">
              <Activity className="w-16 h-16 text-cyber-blue mx-auto mb-4 opacity-50" />
              <h2 className="text-xl font-semibold mb-2">Ready to Analyze</h2>
              <p className="text-gray-400">
                Enter an incident query above to begin analysis
              </p>
            </div>
          )}
        </div>

        {/* Sidebar */}
        {sidebarOpen && (
          <div className="fixed right-4 top-20 bottom-4 w-80">
            <SourcePanel 
              sources={analysisResult?.retrieved_sources || []}
              reasoningSteps={analysisResult?.reasoning_steps || []}
            />
          </div>
        )}
      </div>

      {/* Footer */}
      <footer className="border-t border-cyber-gray mt-12 py-6">
        <div className="container mx-auto px-4 text-center text-gray-400 text-sm">
          <p>OpsAgent - Powered by NVIDIA NIM & AWS SageMaker</p>
        </div>
      </footer>
    </div>
  )
}

