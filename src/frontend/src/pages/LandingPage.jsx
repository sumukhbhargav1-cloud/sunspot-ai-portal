import React, { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { getReportsCount, getRecentRuns } from '../services/api'

const LandingPage = () => {
  const [reportsCount, setReportsCount] = useState(0)
  const [recentRuns, setRecentRuns] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [count, runs] = await Promise.all([
          getReportsCount(),
          getRecentRuns(5)
        ])
        setReportsCount(count)
        setRecentRuns(runs)
      } catch (error) {
        console.error('Failed to fetch data:', error)
      } finally {
        setLoading(false)
      }
    }

    fetchData()
  }, [])

  const ModelCard = ({ name, accuracy, task, color }) => (
    <div className="card sunspot-glow hover:sunspot-glow transition-all duration-300">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold text-sunspot-white">{name}</h3>
        <div className={`w-3 h-3 rounded-full ${color}`}></div>
      </div>
      <div className="text-2xl font-bold text-sunspot-yellow mb-2">
        {accuracy}%
      </div>
      <div className="text-sm text-gray-400 capitalize">{task}</div>
      <div className="mt-4">
        <div className="w-full bg-gray-700 rounded-full h-2">
          <div
            className="bg-sunspot-yellow h-2 rounded-full transition-all duration-1000"
            style={{ width: `${accuracy}%` }}
          ></div>
        </div>
      </div>
    </div>
  )

  return (
    <div className="min-h-screen gradient-bg">
      {/* Hero Section */}
      <section className="py-20 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="text-center">
            <h1 className="text-5xl md:text-6xl font-bold text-sunspot-white mb-6">
              SunSpot{' '}
              <span className="text-sunspot-yellow">AI Portal</span>
            </h1>
            <p className="text-xl md:text-2xl text-gray-300 mb-8 max-w-3xl mx-auto">
              Advanced solar magnetic field analysis using deep learning and ensemble methods. 
              Predict magnetic field strength and detect solar activity patterns with state-of-the-art AI.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
              <Link to="/upload" className="btn-primary text-lg px-8 py-4">
                Analyze Sunspot Image
              </Link>
              <button className="btn-secondary text-lg px-8 py-4">
                View Documentation
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="py-16 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            <div className="card text-center">
              <div className="text-3xl font-bold text-sunspot-yellow mb-2">
                {loading ? '...' : reportsCount.toLocaleString()}
              </div>
              <div className="text-gray-400">Total Analyses</div>
            </div>
            <div className="card text-center">
              <div className="text-3xl font-bold text-sunspot-yellow mb-2">
                85%
              </div>
              <div className="text-gray-400">Average Accuracy</div>
            </div>
            <div className="card text-center">
              <div className="text-3xl font-bold text-sunspot-yellow mb-2">
                5
              </div>
              <div className="text-gray-400">AI Models</div>
            </div>
            <div className="card text-center">
              <div className="text-3xl font-bold text-sunspot-yellow mb-2">
                24/7
              </div>
              <div className="text-gray-400">Monitoring</div>
            </div>
          </div>
        </div>
      </section>

      {/* Models Section */}
      <section className="py-16 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-3xl font-bold text-sunspot-white text-center mb-12">
            AI Model Performance
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            <ModelCard
              name="ResNet50"
              accuracy={87}
              task="Regression & Classification"
              color="bg-green-500"
            />
            <ModelCard
              name="VGG19"
              accuracy={84}
              task="Regression & Classification"
              color="bg-blue-500"
            />
            <ModelCard
              name="EfficientNetB0"
              accuracy={89}
              task="Regression & Classification"
              color="bg-purple-500"
            />
            <ModelCard
              name="XGBoost Ensemble"
              accuracy={91}
              task="Feature Stacking"
              color="bg-orange-500"
            />
            <ModelCard
              name="Random Forest"
              accuracy={88}
              task="Feature Stacking"
              color="bg-red-500"
            />
            <ModelCard
              name="Final Ensemble"
              accuracy={93}
              task="Weighted Average"
              color="bg-sunspot-yellow"
            />
          </div>
        </div>
      </section>

      {/* Recent Activity */}
      <section className="py-16 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-3xl font-bold text-sunspot-white text-center mb-12">
            Recent Analyses
          </h2>
          <div className="card">
            {loading ? (
              <div className="text-center py-8">
                <div className="loading-spinner"></div>
                <p className="text-gray-400 mt-4">Loading recent analyses...</p>
              </div>
            ) : recentRuns.length > 0 ? (
              <div className="overflow-x-auto">
                <table className="w-full">
                  <thead>
                    <tr className="border-b border-gray-700">
                      <th className="text-left py-3 px-4 text-sunspot-yellow">Time</th>
                      <th className="text-left py-3 px-4 text-sunspot-yellow">User</th>
                      <th className="text-left py-3 px-4 text-sunspot-yellow">Field Strength</th>
                      <th className="text-left py-3 px-4 text-sunspot-yellow">Activity</th>
                      <th className="text-left py-3 px-4 text-sunspot-yellow">Confidence</th>
                    </tr>
                  </thead>
                  <tbody>
                    {recentRuns.map((run, index) => (
                      <tr key={run.id} className="border-b border-gray-800 last:border-b-0">
                        <td className="py-3 px-4">
                          {new Date(run.timestamp).toLocaleDateString()}
                        </td>
                        <td className="py-3 px-4">{run.user_name}</td>
                        <td className="py-3 px-4">
                          {run.regression_result ? `${run.regression_result.toFixed(1)} G` : 'N/A'}
                        </td>
                        <td className="py-3 px-4">
                          {run.classification_result || 'N/A'}
                        </td>
                        <td className="py-3 px-4">
                          {run.classification_confidence ? 
                            `${(run.classification_confidence * 100).toFixed(1)}%` : 'N/A'}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            ) : (
              <div className="text-center py-8">
                <p className="text-gray-400">No recent analyses found.</p>
                <Link to="/upload" className="btn-primary mt-4 inline-block">
                  Start First Analysis
                </Link>
              </div>
            )}
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-16 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-3xl font-bold text-sunspot-white text-center mb-12">
            Advanced Features
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="card text-center">
              <div className="w-16 h-16 bg-sunspot-yellow rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-2xl text-sunspot-black">🧠</span>
              </div>
              <h3 className="text-xl font-semibold text-sunspot-white mb-2">
                Deep Learning
              </h3>
              <p className="text-gray-400">
                State-of-the-art CNN architectures for accurate magnetic field analysis
              </p>
            </div>
            <div className="card text-center">
              <div className="w-16 h-16 bg-sunspot-yellow rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-2xl text-sunspot-black">📊</span>
              </div>
              <h3 className="text-xl font-semibold text-sunspot-white mb-2">
                Ensemble Methods
              </h3>
              <p className="text-gray-400">
                Combine multiple models for improved accuracy and reliability
              </p>
            </div>
            <div className="card text-center">
              <div className="w-16 h-16 bg-sunspot-yellow rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-2xl text-sunspot-black">📄</span>
              </div>
              <h3 className="text-xl font-semibold text-sunspot-white mb-2">
                PDF Reports
              </h3>
              <p className="text-gray-400">
                Professional, printable reports with detailed analysis and visualizations
              </p>
            </div>
          </div>
        </div>
      </section>
    </div>
  )
}

export default LandingPage