import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const checkAuthStatus = async () => {
  const response = await api.get('/api/status')
  return response.data
}

export const initiateLogin = async () => {
  const response = await api.get('/auth/login')
  return response.data
}

export const sendTask = async (task, params = null) => {
  const response = await api.post('/api/task', { task, params })
  return response.data
}

export const getTodaysCalendar = async () => {
  const response = await api.get('/api/calendar/today')
  return response.data
}

export const getUnreadEmails = async (maxResults = 10) => {
  const response = await api.get(`/api/emails/unread?max_results=${maxResults}`)
  return response.data
}

export const draftReply = async (email, instructions = '') => {
  const response = await api.post('/api/draft-reply', { email, instructions })
  return response.data
}

export default api

