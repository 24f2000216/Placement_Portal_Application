import { ref } from 'vue'
import { defineStore } from 'pinia'
import adminservice from '@/service/admin.js'

const adminStore = defineStore('admin', () => {
  const students_data = ref([])
  const companies_data = ref([])
  const drives_data = ref({})
  const applications_data = ref([])
  const dashboard_data = ref(null)
  const base_card = ref(null)
  const loading = ref(false)

  async function run(loader) {
    loading.value = true
    base_card.value = null
    try {
      return await loader()
    } finally {
      loading.value = false
    }
  }

  async function dashboard() {
    return run(async () => {
      const response = await adminservice.get_dashboard()
      dashboard_data.value = response
      base_card.value = response?.Cards || {}
    })
  }

  async function student() {
    return run(async () => {
      const response = await adminservice.get_student()
      students_data.value = response?.Students || []
      base_card.value = response?.Cards || {}
    })
  }

  async function company() {
    return run(async () => {
      const response = await adminservice.get_company()
      companies_data.value = response?.Companies || []
      base_card.value = response?.Cards || {}
    })
  }

  async function drive() {
    return run(async () => {
      const response = await adminservice.get_placement()
      drives_data.value = response?.Drive || {}
      base_card.value = response?.Cards || {}
    })
  }

  async function application() {
    return run(async () => {
      const response = await adminservice.get_application()
      applications_data.value = response?.Application || []
      base_card.value = response?.Cards || {}
    })
  }

  async function block(id, role) {
    const response = await adminservice.block(id, role)
    if (response.status_code === 0) {
      if (role === 'Student') await student()
      else await company()
    }
    return response
  }

  async function verify(id, key = 'Company') {
    const response = await adminservice.verify(id, key)
    if (response.status_code === 0) {
      if (key === 'Company') await company()
      else await drive()
    }
    return response
  }

  async function rejected(id) {
    const response = await adminservice.rejected(id)
    if (response.status_code === 0) await drive()
    return response
  }

  async function search(searchKey, key) {
    return adminservice.search(searchKey, key)
  }

  async function download(role) {
    return adminservice.download(role)
  }

  return {
    students_data,
    companies_data,
    drives_data,
    applications_data,
    dashboard_data,
    base_card,
    loading,
    dashboard,
    student,
    company,
    drive,
    application,
    block,
    verify,
    rejected,
    search,
    download,
  }
})

export default adminStore
