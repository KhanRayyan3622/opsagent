import { useState } from 'react'
import { CheckCircle, AlertCircle, TrendingUp, Activity, ChevronDown, ChevronUp } from 'lucide-react'

export default function ResultCard({ result }) {
  const [expandedRecommendations, setExpandedRecommendations] = useState({})
  const [showDetails, setShowDetails] = useState(true)

  const toggleRecommendation = (index) => {
    setExpandedRecommendations(prev => ({
      ...prev,
      [index]: !prev[index]
    }))
  }

  const getConfidenceColor = (confidence) => {
    if (confidence >= 75) return 'text-cyber-green'
    if (confidence >= 50) return 'text-yellow-400'
    return 'text-cyber-red'
  }

  const getConfidenceBg = (confidence) => {
    if (confidence >= 75) return 'bg-cyber-green'
    if (confidence >= 50) return 'bg-yellow-400'
    return 'bg-cyber-red'
  }

  return (
    <div className="space-y-6">
      {/* Root Cause */}
      <div className="bg-cyber-gray rounded-lg border border-cyber-purple p-6">
        <div className="flex items-start space-x-4">
          <AlertCircle className="w-6 h-6 text-cyber-red flex-shrink-0 mt-1" />
          <div className="flex-1">
            <h3 className="text-lg font-semibold text-cyber-blue mb-2">
              Root Cause
            </h3>
            <p className="text-gray-300 leading-relaxed">
              {result.root_cause}
            </p>
          </div>
        </div>
      </div>

      {/* Impact */}
      <div className="bg-cyber-gray rounded-lg border border-cyber-purple p-6">
        <div className="flex items-start space-x-4">
          <TrendingUp className="w-6 h-6 text-cyber-green flex-shrink-0 mt-1" />
          <div className="flex-1">
            <h3 className="text-lg font-semibold text-cyber-blue mb-2">
              Impact Assessment
            </h3>
            <p className="text-gray-300 leading-relaxed">
              {result.impact}
            </p>
          </div>
        </div>
      </div>

      {/* Overall Confidence */}
      <div className="bg-cyber-gray rounded-lg border border-cyber-purple p-6">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-lg font-semibold text-cyber-blue">
            Analysis Confidence
          </h3>
          <span className={`text-2xl font-bold ${getConfidenceColor(result.confidence)}`}>
            {result.confidence.toFixed(1)}%
          </span>
        </div>
        <div className="w-full bg-black bg-opacity-50 rounded-full h-3">
          <div
            className={`h-3 rounded-full transition-all ${getConfidenceBg(result.confidence)}`}
            style={{ width: `${result.confidence}%` }}
          />
        </div>
      </div>

      {/* Recommendations */}
      <div className="bg-cyber-gray rounded-lg border border-cyber-purple p-6">
        <h3 className="text-lg font-semibold text-cyber-blue mb-4">
          Recommended Actions
        </h3>
        <div className="space-y-4">
          {result.recommendations.map((rec, index) => (
            <div
              key={index}
              className="bg-black bg-opacity-50 rounded-lg border border-cyber-purple overflow-hidden"
            >
              <button
                onClick={() => toggleRecommendation(index)}
                className="w-full p-4 flex items-center justify-between hover:bg-cyber-purple transition"
              >
                <div className="flex items-center space-x-3 flex-1 text-left">
                  <CheckCircle className="w-5 h-5 text-cyber-green flex-shrink-0" />
                  <span className="font-semibold text-gray-100">
                    {rec.action}
                  </span>
                </div>
                <div className="flex items-center space-x-3">
                  <span className={`text-sm font-semibold ${getConfidenceColor(rec.confidence)}`}>
                    {rec.confidence.toFixed(0)}%
                  </span>
                  {expandedRecommendations[index] ? (
                    <ChevronUp className="w-5 h-5 text-gray-400" />
                  ) : (
                    <ChevronDown className="w-5 h-5 text-gray-400" />
                  )}
                </div>
              </button>
              
              {expandedRecommendations[index] && (
                <div className="p-4 pt-0 space-y-3 border-t border-cyber-purple">
                  <div>
                    <span className="text-sm font-semibold text-cyber-green">Pros:</span>
                    <p className="text-gray-300 mt-1">{rec.pros}</p>
                  </div>
                  <div>
                    <span className="text-sm font-semibold text-cyber-red">Cons:</span>
                    <p className="text-gray-300 mt-1">{rec.cons}</p>
                  </div>
                  <button className="w-full mt-4 px-4 py-2 bg-cyber-blue hover:bg-cyber-purple rounded-lg font-semibold transition">
                    Apply Recommendation
                  </button>
                </div>
              )}
            </div>
          ))}
        </div>
      </div>

      {/* Reasoning Steps */}
      {result.reasoning_steps && result.reasoning_steps.length > 0 && (
        <div className="bg-cyber-gray rounded-lg border border-cyber-purple p-6">
          <button
            onClick={() => setShowDetails(!showDetails)}
            className="w-full flex items-center justify-between mb-4"
          >
            <h3 className="text-lg font-semibold text-cyber-blue">
              Agent Reasoning Steps
            </h3>
            {showDetails ? (
              <ChevronUp className="w-5 h-5 text-gray-400" />
            ) : (
              <ChevronDown className="w-5 h-5 text-gray-400" />
            )}
          </button>
          
          {showDetails && (
            <div className="space-y-2">
              {result.reasoning_steps.map((step, index) => (
                <div
                  key={index}
                  className="flex items-start space-x-3 p-3 bg-black bg-opacity-30 rounded"
                >
                  <Activity className="w-4 h-4 text-cyber-blue flex-shrink-0 mt-1" />
                  <p className="text-sm text-gray-300">{step}</p>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  )
}

