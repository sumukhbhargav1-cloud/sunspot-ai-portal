import React, { useState } from 'react'
import ImageUpload from '../components/ImageUpload'
import AnalysisResults from '../components/AnalysisResults'
import { analyzeImage } from '../services/api'

const UploadPage = () => {
  const [currentStep, setCurrentStep] = useState('upload') // upload, analyzing, results
  const [analysisType, setAnalysisType] = useState('both') // regression, classification, both
  const [results, setResults] = useState(null)
  const [error, setError] = useState(null)
  const [uploadData, setUploadData] = useState(null)

  const handleImageUpload = async (file, formData) => {
    setCurrentStep('analyzing')
    setError(null)
    setUploadData(formData)

    try {
      let result
      if (analysisType === 'both') {
        // Run both analyses
        const [regressionResult, classificationResult] = await Promise.all([
          analyzeImage('regression', file, formData),
          analyzeImage('classification', file, formData)
        ])
        result = {
          regression: regressionResult,
          classification: classificationResult,
          run_id: regressionResult.run_id // Use one of the IDs
        }
      } else {
        result = await analyzeImage(analysisType, file, formData)
      }

      setResults(result)
      setCurrentStep('results')
    } catch (err) {
      setError(err.message || 'Analysis failed. Please try again.')
      setCurrentStep('upload')
    }
  }

  const handleNewAnalysis = () => {
    setCurrentStep('upload')
    setResults(null)
    setError(null)
    setUploadData(null)
  }

  const renderStep = () => {
    switch (currentStep) {
      case 'upload':
        return (
          <div className="fade-in-up">
            <div className="text-center mb-8">
              <h1 className="text-4xl font-bold text-sunspot-white mb-4">
                Analyze Sunspot Image
              </h1>
              <p className="text-xl text-gray-300 max-w-2xl mx-auto">
                Upload a solar magnetogram image to analyze magnetic field strength 
                and detect magnetic activity patterns using our AI models.
              </p>
            </div>

            {/* Analysis Type Selection */}
            <div className="card max-w-2xl mx-auto mb-8">
              <h2 className="text-2xl font-semibold text-sunspot-white mb-4">
                Analysis Type
              </h2>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <button
                  onClick={() => setAnalysisType('regression')}
                  className={`p-4 rounded-lg border-2 transition-all ${
                    analysisType === 'regression'
                      ? 'border-sunspot-yellow bg-sunspot-yellow bg-opacity-10'
                      : 'border-gray-600 hover:border-sunspot-yellow'
                  }`}
                >
                  <div className="text-lg font-semibold text-sunspot-white mb-2">
                    Magnetic Field
                  </div>
                  <div className="text-sm text-gray-400">
                    Predict field strength in Gauss
                  </div>
                </button>
                <button
                  onClick={() => setAnalysisType('classification')}
                  className={`p-4 rounded-lg border-2 transition-all ${
                    analysisType === 'classification'
                      ? 'border-sunspot-yellow bg-sunspot-yellow bg-opacity-10'
                      : 'border-gray-600 hover:border-sunspot-yellow'
                  }`}
                >
                  <div className="text-lg font-semibold text-sunspot-white mb-2">
                    Activity Level
                  </div>
                  <div className="text-sm text-gray-400">
                    Classify high/low magnetic activity
                  </div>
                </button>
                <button
                  onClick={() => setAnalysisType('both')}
                  className={`p-4 rounded-lg border-2 transition-all ${
                    analysisType === 'both'
                      ? 'border-sunspot-yellow bg-sunspot-yellow bg-opacity-10'
                      : 'border-gray-600 hover:border-sunspot-yellow'
                  }`}
                >
                  <div className="text-lg font-semibold text-sunspot-white mb-2">
                    Complete Analysis
                  </div>
                  <div className="text-sm text-gray-400">
                    Both field strength and activity
                  </div>
                </button>
              </div>
            </div>

            <ImageUpload 
              onUpload={handleImageUpload}
              analysisType={analysisType}
            />
          </div>
        )

      case 'analyzing':
        return (
          <div className="text-center py-16">
            <div className="loading-spinner mx-auto mb-6"></div>
            <h2 className="text-2xl font-semibold text-sunspot-white mb-4">
              Analyzing Sunspot Image
            </h2>
            <p className="text-gray-400 max-w-md mx-auto">
              Processing image with {analysisType === 'both' ? 'multiple AI models' : analysisType}...
              This may take a few moments.
            </p>
            <div className="mt-8 max-w-md mx-auto">
              <div className="progress-bar">
                <div 
                  className="progress-fill" 
                  style={{ width: '70%' }} // Simulated progress
                ></div>
              </div>
              <div className="flex justify-between text-sm text-gray-400 mt-2">
                <span>Processing</span>
                <span>70%</span>
              </div>
            </div>
          </div>
        )

      case 'results':
        return (
          <AnalysisResults
            results={results}
            analysisType={analysisType}
            uploadData={uploadData}
            onNewAnalysis={handleNewAnalysis}
          />
        )

      default:
        return null
    }
  }

  return (
    <div className="min-h-screen gradient-bg py-8">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        {error && (
          <div className="mb-8 p-4 bg-red-900 bg-opacity-50 border border-red-700 rounded-lg">
            <div className="flex items-center">
              <div className="text-red-400 mr-3">⚠️</div>
              <div>
                <h3 className="text-lg font-semibold text-red-400">Error</h3>
                <p className="text-red-300">{error}</p>
              </div>
            </div>
          </div>
        )}

        {renderStep()}
      </div>
    </div>
  )
}

export default UploadPage