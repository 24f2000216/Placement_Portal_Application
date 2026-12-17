import { ref } from 'vue'
import { defineStore } from 'pinia'
import companyservice from '@/service/company.js'

const companyStore = defineStore('company', () => {
  const drive_data = ref([])
  const application_data = ref([])
  const base_card = ref(null)
  const dashboard_data = ref(null)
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

  async function dashboard(userId) {
    return run(async () => {
      const response = await companyservice.dashboard(userId)
      dashboard_data.value = response
      base_card.value = response?.Cards || {}
    })
  }

  async function placement(userId) {
    return run(async () => {
      const response = await companyservice.placement(userId)
      drive_data.value = response?.Drive || []
      base_card.value = response?.Cards || {}
    })
  }

  async function application(userId) {
    return run(async () => {
      const response = await companyservice.application(userId)
      application_data.value = response?.Application || []
      base_card.value = response?.Cards || {}
    })
  }

  async function profile(userId) {
    return companyservice.profile(userId)
  }

  async function search(user, searchKey, key) {
    return companyservice.search(user, searchKey, key)
  }

  async function download(key) {
    return companyservice.download(key)
  }

  async function make_drive(data) {
    const response = await companyservice.make_drive(data)
    if (response.status_code === 0 && response.user_id) {
      await placement(response.user_id)
    }
    return response
  }

  async function update_status(id, key) {
    return companyservice.updatestatus(id, key)
  }

  return {
    drive_data,
    application_data,
    base_card,
    dashboard_data,
    loading,
    dashboard,
    placement,
    application,
    profile,
    search,
    download,
    make_drive,
    update_status,
  }
})

export default companyStore
