import React, { useState, useRef } from 'react'

const ImageUpload = ({ onUpload, analysisType }) => {
  const [selectedFile, setSelectedFile] = useState(null)
  const [previewUrl, setPreviewUrl] = useState(null)
  const [isDragging, setIsDragging] = useState(false)
  const [formData, setFormData] = useState({
    user_name: '',
    user_email: '',
    observation_date: '',
    image_source: 'SDO-HMI'
  })
  const fileInputRef = useRef(null)

  const handleDragOver = (e) => {
    e.preventDefault()
    setIsDragging(true)
  }

  const handleDragLeave = (e) => {
    e.preventDefault()
    setIsDragging(false)
  }

  const handleDrop = (e) => {
    e.preventDefault()
    setIsDragging(false)
    const file = e.dataTransfer.files[0]
    if (file && file.type.startsWith('image/')) {
      handleFileSelect(file)
    }
  }

  const handleFileSelect = (file) => {
    setSelectedFile(file)
    const url = URL.createObjectURL(file)
    setPreviewUrl(url)
  }

  const handleFileInput = (e) => {
    const file = e.target.files[0]
    if (file) {
      handleFileSelect(file)
    }
  }

  const handleInputChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    })
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    if (!selectedFile) {
      alert('Please select an image file')
      return
    }

    if (!formData.user_name || !formData.user_email || !formData.observation_date) {
      alert('Please fill in all required fields')
      return
    }

    onUpload(selectedFile, formData)
  }

  const getAnalysisDescription = () => {
    switch (analysisType) {
      case 'regression':
        return 'Magnetic Field Strength Prediction'
      case 'classification':
        return 'Magnetic Activity Classification'
      case 'both':
        return 'Complete Magnetic Analysis'
      default:
        return 'Solar Image Analysis'
    }
  }

  return (
    <div className="card max-w-4xl mx-auto">
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Image Upload Section */}
        <div>
          <h2 className="text-2xl font-semibold text-sunspot-white mb-4">
            Upload Image
          </h2>
          
          <div
            className={`border-2 border-dashed rounded-lg p-8 text-center transition-colors ${
              isDragging
                ? 'border-sunspot-yellow bg-sunspot-yellow bg-opacity-10'
                : 'border-gray-600 hover:border-sunspot-yellow'
            }`}
            onDragOver={handleDragOver}
            onDragLeave={handleDragLeave}
            onDrop={handleDrop}
            onClick={() => fileInputRef.current?.click()}
          >
            <input
              type="file"
              ref={fileInputRef}
              onChange={handleFileInput}
              accept="image/*,.fits,.fit"
              className="hidden"
            />
            
            {previewUrl ? (
              <div className="space-y-4">
                <img
                  src={previewUrl}
                  alt="Preview"
                  className="max-h-48 mx-auto rounded-lg shadow-lg"
                />
                <p className="text-sm text-gray-400">
                  {selectedFile.name}
                </p>
                <button
                  type="button"
                  onClick={(e) => {
                    e.stopPropagation()
                    setSelectedFile(null)
                    setPreviewUrl(null)
                  }}
                  className="text-red-400 hover:text-red-300 text-sm"
                >
                  Remove Image
                </button>
              </div>
            ) : (
              <div>
                <div className="w-16 h-16 bg-gray-700 rounded-full flex items-center justify-center mx-auto mb-4">
                  <span className="text-2xl">📁</span>
                </div>
                <p className="text-sunspot-white mb-2">
                  Drop your sunspot image here or click to browse
                </p>
                <p className="text-sm text-gray-400">
                  Supports JPG, PNG, FITS formats
                </p>
              </div>
            )}
          </div>

          <div className="mt-6 p-4 bg-gray-800 rounded-lg">
            <h3 className="text-sunspot-white font-semibold mb-2">
              Supported Formats:
            </h3>
            <ul className="text-sm text-gray-400 space-y-1">
              <li>• JPEG, PNG images</li>
              <li>• FITS files (Flexible Image Transport System)</li>
              <li>• Recommended: 512x512 pixels or larger</li>
              <li>• Optimal: SDO/HMI or SOHO/MDI magnetograms</li>
            </ul>
          </div>
        </div>

        {/* Metadata Form */}
        <div>
          <h2 className="text-2xl font-semibold text-sunspot-white mb-4">
            Analysis Details
          </h2>
          
          <form onSubmit={handleSubmit} className="space-y-6">
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Full Name *
              </label>
              <input
                type="text"
                name="user_name"
                value={formData.user_name}
                onChange={handleInputChange}
                className="input-field"
                placeholder="Enter your name"
                required
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Email Address *
              </label>
              <input
                type="email"
                name="user_email"
                value={formData.user_email}
                onChange={handleInputChange}
                className="input-field"
                placeholder="your.email@example.com"
                required
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Observation Date *
              </label>
              <input
                type="date"
                name="observation_date"
                value={formData.observation_date}
                onChange={handleInputChange}
                className="input-field"
                required
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-300 mb-2">
                Image Source
              </label>
              <select
                name="image_source"
                value={formData.image_source}
                onChange={handleInputChange}
                className="input-field"
              >
                <option value="SDO-HMI">SDO/HMI (Solar Dynamics Observatory)</option>
                <option value="SOHO-MDI">SOHO/MDI (Solar and Heliospheric Observatory)</option>
                <option value="Other">Other Source</option>
              </select>
            </div>

            <div className="p-4 bg-sunspot-yellow bg-opacity-10 border border-sunspot-yellow rounded-lg">
              <h3 className="text-sunspot-yellow font-semibold mb-2">
                Analysis Type: {getAnalysisDescription()}
              </h3>
              <p className="text-sm text-gray-300">
                {analysisType === 'both' 
                  ? 'This analysis will predict magnetic field strength and classify magnetic activity level using multiple AI models.'
                  : analysisType === 'regression'
                  ? 'This analysis will predict the magnetic field strength in Gauss using regression models.'
                  : 'This analysis will classify the image as high or low magnetic activity.'}
              </p>
            </div>

            <button
              type="submit"
              disabled={!selectedFile}
              className={`w-full py-4 px-6 rounded-lg font-semibold text-lg transition-colors ${
                selectedFile
                  ? 'btn-primary'
                  : 'bg-gray-600 text-gray-400 cursor-not-allowed'
              }`}
            >
              Start Analysis
            </button>
          </form>
        </div>
      </div>
    </div>
  )
}

export default ImageUpload