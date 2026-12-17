import api from '@/service/api.js'
import { saveResponseBlob } from '@/service/download.js'

const adminservice = {
  async get_student() {
    const response = await api.get('/admin/Student')
    return response.data
  },

  async get_dashboard() {
    const response = await api.get('/admin/Dashboard')
    return response.data
  },

  async get_company() {
    const response = await api.get('/admin/Company')
    return response.data
  },

  async get_placement() {
    const response = await api.get('/admin/Drives')
    return response.data
  },

  async get_application() {
    const response = await api.get('/admin/Application')
    return response.data
  },

  async block(id, role) {
    const response = await api.patch(`/admin/${role}/${id}`)
    return response.data
  },

  async verify(id, key) {
    const response = await api.patch(`/admin-verify/${key}/${id}`)
    return response.data
  },

  async rejected(id) {
    const response = await api.patch(`/admin-verify/reject_drive/${id}`)
    return response.data
  },

  async search(searchKey, key) {
    const response = await api.get('/admin/search', {
      params: { role: searchKey, key },
    })
    return response.data
  },

  async download(role) {
    const response = await api.get('/admin/download', {
      params: { role },
      responseType: 'blob',
    })
    await saveResponseBlob(response, `${role.toUpperCase()}_Report.csv`)
    return { status_code: 0 }
  },
}

export default adminservice
