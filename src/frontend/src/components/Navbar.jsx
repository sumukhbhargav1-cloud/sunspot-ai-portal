import React, { useState, useEffect } from 'react'
import { Link, useLocation } from 'react-router-dom'
import { getReportsCount } from '../services/api'

const Navbar = () => {
  const [reportsCount, setReportsCount] = useState(0)
  const location = useLocation()

  useEffect(() => {
    const fetchReportsCount = async () => {
      try {
        const count = await getReportsCount()
        setReportsCount(count)
      } catch (error) {
        console.error('Failed to fetch reports count:', error)
      }
    }

    fetchReportsCount()
    // Refresh count every 30 seconds
    const interval = setInterval(fetchReportsCount, 30000)
    return () => clearInterval(interval)
  }, [])

  const isActive = (path) => location.pathname === path

  return (
    <nav className="bg-gray-900 bg-opacity-80 backdrop-blur-sm border-b border-gray-700 sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Logo and Brand */}
          <div className="flex items-center space-x-4">
            <div className="flex-shrink-0">
              <div className="w-10 h-10 bg-sunspot-yellow rounded-lg flex items-center justify-center">
                <span className="text-sunspot-black font-bold text-lg">S</span>
              </div>
            </div>
            <div className="hidden md:block">
              <h1 className="text-xl font-bold text-sunspot-white">
                SunSpot AI Portal
              </h1>
              <p className="text-sm text-gray-400">
                Solar Magnetic Field Analysis
              </p>
            </div>
          </div>

          {/* Navigation Links */}
          <div className="flex items-center space-x-8">
            <Link
              to="/"
              className={`px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                isActive('/')
                  ? 'text-sunspot-yellow border-b-2 border-sunspot-yellow'
                  : 'text-gray-300 hover:text-sunspot-white'
              }`}
            >
              Dashboard
            </Link>
            <Link
              to="/upload"
              className={`px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                isActive('/upload')
                  ? 'text-sunspot-yellow border-b-2 border-sunspot-yellow'
                  : 'text-gray-300 hover:text-sunspot-white'
              }`}
            >
              Analyze Image
            </Link>
          </div>

          {/* Reports Counter */}
          <div className="flex items-center space-x-4">
            <div className="text-right">
              <div className="text-sm text-gray-400">Total Reports</div>
              <div className="text-2xl font-bold text-sunspot-yellow">
                {reportsCount.toLocaleString()}
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Mobile menu */}
      <div className="md:hidden border-t border-gray-700">
        <div className="px-2 pt-2 pb-3 space-y-1">
          <Link
            to="/"
            className={`block px-3 py-2 rounded-md text-base font-medium ${
              isActive('/')
                ? 'text-sunspot-yellow bg-gray-800'
                : 'text-gray-300 hover:text-sunspot-white hover:bg-gray-800'
            }`}
          >
            Dashboard
          </Link>
          <Link
            to="/upload"
            className={`block px-3 py-2 rounded-md text-base font-medium ${
              isActive('/upload')
                ? 'text-sunspot-yellow bg-gray-800'
                : 'text-gray-300 hover:text-sunspot-white hover:bg-gray-800'
            }`}
          >
            Analyze Image
          </Link>
        </div>
      </div>
    </nav>
  )
}

export default Navbar