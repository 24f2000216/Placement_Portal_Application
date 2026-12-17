import api from '@/service/api.js'
import { saveResponseBlob } from '@/service/download.js'

const companyservice = {
  async dashboard(userId) {
    const response = await api.get(`/company/${userId}/dashboard`)
    return response.data
  },

  async placement(userId) {
    const response = await api.get(`/company/${userId}/placement`)
    return response.data
  },

  async profile(userId) {
    const response = await api.get(`/company/profile/${userId}`)
    return response.data
  },

  async application(userId) {
    const response = await api.get(`/company/${userId}/application`)
    return response.data
  },

  async search(user, searchKey, key) {
    const response = await api.get('/company/search', {
      params: { user_id: user.id, search_key: searchKey, key },
    })
    return response.data
  },

  async download(key) {
    const response = await api.get('/company/download', {
      params: { key },
      responseType: 'blob',
    })
    await saveResponseBlob(response, `COMPANY_${key.toUpperCase()}.csv`)
    return { status_code: 0 }
  },

  async make_drive(data) {
    const response = await api.post('/company', {
      Title: data.Title,
      Description: data.Description,
      Salary: data.Salary,
      Location: data.Location,
      Job_Type: data.Job_Type,
      Eligibility_CGPA: data.Eligibility_CGPA,
      Skill_Required: data.Skill_Required,
      Deadline: data.Deadline,
    })
    return response.data
  },

  async updatestatus(id, key) {
    const response = await api.patch(`/company/update_status/${key}/${id}`)
    return response.data
  },
}

export default companyservice
