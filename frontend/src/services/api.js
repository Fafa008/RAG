import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const askQuestion = async (question, k = 5) => {
  const response = await api.post('/api/ask', {
    question,
    k
  })
  return response.data
}

export const getSources = async () => {
  const response = await api.get('/sources')
  return response.data
}

export const healthCheck = async () => {
  const response = await api.get('/')
  return response.data
}

export default api
