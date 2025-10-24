import axios from 'axios'

// Configure axios base URL
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000, // 30 seconds timeout for image processing
})

// Request interceptor for logging
api.interceptors.request.use(
  (config) => {
    console.log(`Making ${config.method?.toUpperCase()} request to ${config.url}`)
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error)
    
    if (error.response) {
      // Server responded with error status
      const message = error.response.data?.detail || error.response.data?.message || 'Server error occurred'
      throw new Error(message)
    } else if (error.request) {
      // Request made but no response received
      throw new Error('No response from server. Please check your connection.')
    } else {
      // Something else happened
      throw new Error('Request failed. Please try again.')
    }
  }
)

export const analyzeImage = async (analysisType, file, formData) => {
  const formDataToSend = new FormData()
  formDataToSend.append('file', file)
  formDataToSend.append('user_name', formData.user_name)
  formDataToSend.append('user_email', formData.user_email)
  formDataToSend.append('observation_date', formData.observation_date)
  formDataToSend.append('image_source', formData.image_source)

  const endpoint = analysisType === 'regression' 
    ? '/infer/regression'
    : '/infer/classification'

  const response = await api.post(endpoint, formDataToSend, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  })

  return response.data
}

export const generateReport = async (runId) => {
  const response = await api.get(`/report/${runId}`, {
    responseType: 'blob', // Important for file download
  })

  return response.data
}

export const getReportsCount = async () => {
  const response = await api.get('/runs/count')
  return response.data.total_reports
}

export const getRecentRuns = async (limit = 10) => {
  const response = await api.get('/runs', {
    params: { limit }
  })
  return response.data.runs
}

export const healthCheck = async () => {
  const response = await api.get('/health')
  return response.data
}

export default api