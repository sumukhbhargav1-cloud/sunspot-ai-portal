import React, { useState } from 'react'
import { generateReport } from '../services/api'

const AnalysisResults = ({ results, analysisType, uploadData, onNewAnalysis }) => {
  const [generatingReport, setGeneratingReport] = useState(false)

  const handleDownloadReport = async () => {
    if (!results.run_id) {
      alert('No analysis results available for report generation')
      return
    }

    setGeneratingReport(true)
    try {
      const pdfBlob = await generateReport(results.run_id)
      
      // Create download link
      const url = window.URL.createObjectURL(pdfBlob)
      const a = document.createElement('a')
      a.style.display = 'none'
      a.href = url
      a.download = `sunspot_analysis_${results.run_id}.pdf`
      document.body.appendChild(a)
      a.click()
      window.URL.revokeObjectURL(url)
      document.body.removeChild(a)
    } catch (error) {
      console.error('Failed to download report:', error)
      alert('Failed to generate report. Please try again.')
    } finally {
      setGeneratingReport(false)
    }
  }

  const renderRegressionResults = () => {
    if (!results.regression && analysisType !== 'regression' && analysisType !== 'both') {
      return null
    }

    const data = results.regression || results
    const fieldStrength = data.predicted_field_strength || data.ensemble_prediction

    return (
      <div className="card mb-6">
        <h2 className="text-2xl font-semibold text-sunspot-white mb-4">
          Magnetic Field Strength Analysis
        </h2>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6">
          <div className="text-center p-4 bg-gray-800 rounded-lg">
            <div className="text-3xl font-bold text-sunspot-yellow mb-2">
              {fieldStrength ? fieldStrength.toFixed(1) : 'N/A'} G
            </div>
            <div className="text-sm text-gray-400">Predicted Field Strength</div>
          </div>
          
          <div className="text-center p-4 bg-gray-800 rounded-lg">
            <div className="text-3xl font-bold text-sunspot-yellow mb-2">
              {data.uncertainty ? data.uncertainty.toFixed(1) : 'N/A'} G
            </div>
            <div className="text-sm text-gray-400">Uncertainty</div>
          </div>
          
          <div className="text-center p-4 bg-gray-800 rounded-lg">
            <div className="text-3xl font-bold text-sunspot-yellow mb-2">
              {data.model_contributions ? Object.keys(data.model_contributions).length : 'N/A'}
            </div>
            <div className="text-sm text-gray-400">Models Used</div>
          </div>
        </div>

        {data.model_contributions && (
          <div>
            <h3 className="text-lg font-semibold text-sunspot-white mb-3">
              Model Contributions
            </h3>
            <div className="space-y-2">
              {Object.entries(data.model_contributions).map(([model, contribution]) => (
                <div key={model} className="flex items-center justify-between">
                  <span className="text-gray-300 capitalize">{model}</span>
                  <div className="flex items-center space-x-3">
                    <div className="w-32 bg-gray-700 rounded-full h-2">
                      <div
                        className="bg-sunspot-yellow h-2 rounded-full"
                        style={{ width: `${contribution}%` }}
                      ></div>
                    </div>
                    <span className="text-sunspot-yellow w-12 text-right">
                      {contribution.toFixed(1)}%
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    )
  }

  const renderClassificationResults = () => {
    if (!results.classification && analysisType !== 'classification' && analysisType !== 'both') {
      return null
    }

    const data = results.classification || results

    return (
      <div className="card mb-6">
        <h2 className="text-2xl font-semibold text-sunspot-white mb-4">
          Magnetic Activity Classification
        </h2>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
          <div className="text-center p-6 bg-gray-800 rounded-lg">
            <div className={`text-2xl font-bold mb-2 ${
              data.classification === 'High Magnetic Activity' 
                ? 'text-red-400' 
                : 'text-green-400'
            }`}>
              {data.classification || data.final_class}
            </div>
            <div className="text-sm text-gray-400">Classification Result</div>
          </div>
          
          <div className="text-center p-6 bg-gray-800 rounded-lg">
            <div className="text-2xl font-bold text-sunspot-yellow mb-2">
              {data.confidence ? (data.confidence * 100).toFixed(1) : 'N/A'}%
            </div>
            <div className="text-sm text-gray-400">Confidence Level</div>
          </div>
        </div>

        {data.model_votes && (
          <div>
            <h3 className="text-lg font-semibold text-sunspot-white mb-3">
              Model Consensus
            </h3>
            <div className="space-y-3">
              {Object.entries(data.model_votes).map(([model, vote]) => (
                <div key={model} className="flex items-center justify-between p-3 bg-gray-800 rounded-lg">
                  <span className="text-gray-300 capitalize">{model}</span>
                  <div className="flex items-center space-x-4">
                    <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                      vote.vote === 'High Magnetic Activity'
                        ? 'bg-red-500 bg-opacity-20 text-red-400'
                        : 'bg-green-500 bg-opacity-20 text-green-400'
                    }`}>
                      {vote.vote}
                    </span>
                    <span className="text-sunspot-yellow w-16 text-right">
                      {(vote.confidence * 100).toFixed(1)}%
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    )
  }

  const getInterpretation = () => {
    let interpretation = []

    // Regression interpretation
    if (analysisType === 'regression' || analysisType === 'both') {
      const fieldStrength = results.regression?.predicted_field_strength || results.ensemble_prediction
      if (fieldStrength) {
        if (fieldStrength > 500) {
          interpretation.push('High magnetic field strength detected. Potential for solar flare activity.')
        } else if (fieldStrength > 200) {
          interpretation.push('Moderate magnetic field strength. Normal solar activity levels.')
        } else {
          interpretation.push('Low magnetic field strength. Quiet solar conditions.')
        }
      }
    }

    // Classification interpretation
    if (analysisType === 'classification' || analysisType === 'both') {
      const classification = results.classification?.classification || results.final_class
      if (classification === 'High Magnetic Activity') {
        interpretation.push('Elevated magnetic activity detected. Monitor for potential space weather events.')
      } else if (classification === 'Low Magnetic Activity') {
        interpretation.push('Low magnetic activity confirmed. Standard monitoring procedures recommended.')
      }
    }

    return interpretation.length > 0 ? interpretation : [
      'Analysis complete. Review results above for detailed interpretation.'
    ]
  }

  return (
    <div className="fade-in-up">
      <div className="text-center mb-8">
        <h1 className="text-4xl font-bold text-sunspot-white mb-2">
          Analysis Complete
        </h1>
        <p className="text-xl text-gray-300">
          Results for {uploadData?.image_source} image from {uploadData?.observation_date}
        </p>
      </div>

      {/* Results Sections */}
      {renderRegressionResults()}
      {renderClassificationResults()}

      {/* Interpretation */}
      <div className="card mb-6">
        <h2 className="text-2xl font-semibold text-sunspot-white mb-4">
          Scientific Interpretation
        </h2>
        <div className="space-y-3">
          {getInterpretation().map((item, index) => (
            <div key={index} className="flex items-start space-x-3">
              <div className="w-2 h-2 bg-sunspot-yellow rounded-full mt-2 flex-shrink-0"></div>
              <p className="text-gray-300">{item}</p>
            </div>
          ))}
        </div>
      </div>

      {/* Action Buttons */}
      <div className="card">
        <div className="flex flex-col sm:flex-row gap-4 justify-between items-center">
          <div className="text-gray-400">
            Run ID: <span className="font-mono text-sunspot-white">{results.run_id}</span>
          </div>
          
          <div className="flex gap-4">
            <button
              onClick={onNewAnalysis}
              className="btn-secondary"
            >
              New Analysis
            </button>
            
            <button
              onClick={handleDownloadReport}
              disabled={generatingReport}
              className="btn-primary flex items-center space-x-2"
            >
              {generatingReport ? (
                <>
                  <div className="w-4 h-4 border-2 border-sunspot-black border-t-transparent rounded-full animate-spin"></div>
                  <span>Generating...</span>
                </>
              ) : (
                <>
                  <span>📄</span>
                  <span>Download PDF Report</span>
                </>
              )}
            </button>
          </div>
        </div>
      </div>

      {/* Technical Details */}
      <div className="card mt-6">
        <h2 className="text-lg font-semibold text-sunspot-white mb-3">
          Technical Details
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
          <div>
            <span className="text-gray-400">Analysis Timestamp:</span>
            <span className="text-sunspot-white ml-2">
              {new Date().toLocaleString()}
            </span>
          </div>
          <div>
            <span className="text-gray-400">Analysis Type:</span>
            <span className="text-sunspot-white ml-2 capitalize">
              {analysisType}
            </span>
          </div>
          <div>
            <span className="text-gray-400">User:</span>
            <span className="text-sunspot-white ml-2">
              {uploadData?.user_name}
            </span>
          </div>
          <div>
            <span className="text-gray-400">Image Source:</span>
            <span className="text-sunspot-white ml-2">
              {uploadData?.image_source}
            </span>
          </div>
        </div>
      </div>
    </div>
  )
}

export default AnalysisResults