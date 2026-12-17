import api from '@/service/api.js'
import { saveResponseBlob } from '@/service/download.js'

const studentservice = {
  async dashboard(userId) {
    const response = await api.get(`/student/dashboard/${userId}`)
    return response.data
  },

  async Drive(userId) {
    const response = await api.get(`/student/drive/${userId}`)
    return response.data
  },

  async Application(userId) {
    const response = await api.get(`/student/application/${userId}`)
    return response.data
  },

  async apply(id, userId) {
    const response = await api.post(`/student/${userId}/${id}`)
    return response.data
  },

  async profile(userId) {
    const response = await api.get(`/student/profile/${userId}`)
    return response.data
  },

  async search(userId, id) {
    const response = await api.get(`/student/search/${userId}/${id}`)
    return response.data
  },

  async download(userId) {
    const response = await api.get(`/student/download/${userId}`, {
      responseType: 'blob',
    })
    await saveResponseBlob(response, 'MY_APPLICATIONS.csv')
    return { status_code: 0 }
  },
}

export default studentservice
