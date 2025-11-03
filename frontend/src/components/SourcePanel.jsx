import { useState } from 'react'
import { FileText, ChevronDown, ChevronUp, ExternalLink } from 'lucide-react'

export default function SourcePanel({ sources, reasoningSteps }) {
  const [expandedSources, setExpandedSources] = useState({})

  const toggleSource = (index) => {
    setExpandedSources(prev => ({
      ...prev,
      [index]: !prev[index]
    }))
  }

  return (
    <div className="h-full bg-cyber-gray rounded-lg border border-cyber-purple p-4 overflow-y-auto">
      <h3 className="text-lg font-semibold text-cyber-blue mb-4 flex items-center space-x-2">
        <FileText className="w-5 h-5" />
        <span>Retrieved Sources</span>
      </h3>

      {sources.length === 0 ? (
        <div className="text-center py-8 text-gray-400">
          <FileText className="w-12 h-12 mx-auto mb-3 opacity-50" />
          <p className="text-sm">No sources retrieved yet</p>
          <p className="text-xs mt-2">Submit a query to see retrieved documents</p>
        </div>
      ) : (
        <div className="space-y-3">
          {sources.map((source, index) => (
            <div
              key={index}
              className="bg-black bg-opacity-50 rounded-lg border border-cyber-purple overflow-hidden"
            >
              <button
                onClick={() => toggleSource(index)}
                className="w-full p-3 flex items-center justify-between hover:bg-cyber-purple transition"
              >
                <div className="flex items-center space-x-2 flex-1 text-left">
                  <FileText className="w-4 h-4 text-cyber-blue flex-shrink-0" />
                  <span className="text-sm font-medium text-gray-200 truncate">
                    {source.source || `Source ${index + 1}`}
                  </span>
                </div>
                <div className="flex items-center space-x-2">
                  <span className="text-xs text-gray-400">
                    {(source.similarity * 100).toFixed(0)}%
                  </span>
                  {expandedSources[index] ? (
                    <ChevronUp className="w-4 h-4 text-gray-400" />
                  ) : (
                    <ChevronDown className="w-4 h-4 text-gray-400" />
                  )}
                </div>
              </button>
              
              {expandedSources[index] && (
                <div className="p-3 pt-0 border-t border-cyber-purple">
                  <p className="text-xs text-gray-300 leading-relaxed">
                    {source.content}
                  </p>
                  <div className="mt-2 flex items-center justify-between text-xs">
                    <span className="text-gray-400">
                      Similarity: {(source.similarity * 100).toFixed(2)}%
                    </span>
                    <button className="text-cyber-blue hover:text-cyber-purple flex items-center space-x-1">
                      <span>View</span>
                      <ExternalLink className="w-3 h-3" />
                    </button>
                  </div>
                </div>
              )}
            </div>
          ))}
        </div>
      )}

      {/* Reasoning Steps Summary */}
      {reasoningSteps && reasoningSteps.length > 0 && (
        <div className="mt-6 pt-6 border-t border-cyber-purple">
          <h4 className="text-sm font-semibold text-cyber-blue mb-3">
            Agent Steps
          </h4>
          <div className="space-y-2">
            {reasoningSteps.map((step, index) => (
              <div key={index} className="text-xs text-gray-400 flex items-start space-x-2">
                <span className="text-cyber-blue font-mono">{index + 1}.</span>
                <span>{step}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

