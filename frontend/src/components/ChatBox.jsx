import { useState } from 'react'
import { Send, Loader } from 'lucide-react'

export default function ChatBox({ onAnalyze, isLoading }) {
  const [query, setQuery] = useState('')

  const handleSubmit = (e) => {
    e.preventDefault()
    if (query.trim() && !isLoading) {
      onAnalyze(query)
      setQuery('')
    }
  }

  return (
    <div className="w-full">
      <h2 className="text-xl font-semibold mb-4 text-cyber-blue">
        Incident Report
      </h2>
      
      <form onSubmit={handleSubmit} className="space-y-4">
        <textarea
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Enter incident description, e.g., 'CPU utilization on service A spiked 300% in the last hour — investigate.'"
          className="w-full bg-black bg-opacity-50 border border-cyber-purple rounded-lg p-4 text-gray-100 placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-cyber-blue resize-none"
          rows="4"
          disabled={isLoading}
        />
        
        <div className="flex items-center justify-between">
          <p className="text-sm text-gray-400">
            OpsAgent will retrieve relevant docs, analyze, and propose solutions
          </p>
          <button
            type="submit"
            disabled={!query.trim() || isLoading}
            className="flex items-center space-x-2 px-6 py-3 bg-cyber-blue hover:bg-cyber-purple disabled:opacity-50 disabled:cursor-not-allowed rounded-lg font-semibold transition"
          >
            {isLoading ? (
              <>
                <Loader className="w-5 h-5 animate-spin" />
                <span>Analyzing...</span>
              </>
            ) : (
              <>
                <Send className="w-5 h-5" />
                <span>Analyze Incident</span>
              </>
            )}
          </button>
        </div>
      </form>

      {/* Example Queries */}
      <div className="mt-6 pt-6 border-t border-cyber-purple">
        <p className="text-sm text-gray-400 mb-3">Example Queries:</p>
        <div className="flex flex-wrap gap-2">
          {[
            "CPU utilization spiked 300%",
            "Error logs showing 500 errors",
            "Memory usage above 90%",
            "Service degradation detected"
          ].map((example, idx) => (
            <button
              key={idx}
              onClick={() => {
                setQuery(example)
                onAnalyze(example)
              }}
              className="px-3 py-1 text-xs bg-black bg-opacity-50 border border-cyber-purple rounded hover:bg-cyber-purple transition"
              disabled={isLoading}
            >
              {example}
            </button>
          ))}
        </div>
      </div>
    </div>
  )
}

