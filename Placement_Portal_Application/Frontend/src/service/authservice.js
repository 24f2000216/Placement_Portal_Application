import api from '@/service/api.js'

const authservice = {
  async register(userData) {
    const response = await api.post('/register', userData)
    return response.data
  },

  async login(credentials) {
    const response = await api.post('/login', {
      email: credentials.email,
      password: credentials.password,
    })
    return response.data
  },

  async logout(userId, role) {
    const prefix =
      role === 'Admin' ? 'admin' : role === 'Company' ? 'company' : 'student'
    const response = await api.get(`/${prefix}/logout/${userId}`)
    return response.data
  },

  async me() {
    const response = await api.get('/api/health')
    return response.data
  },
}

export default authservice
