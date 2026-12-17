import { ref } from 'vue'
import { defineStore } from 'pinia'
import studentservice from '@/service/student.js'

const studentStore = defineStore('student', () => {
  const placement_data = ref([])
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
      const response = await studentservice.dashboard(userId)
      dashboard_data.value = response
      base_card.value = response?.Cards || {}
    })
  }

  async function Drive(userId) {
    return run(async () => {
      const response = await studentservice.Drive(userId)
      placement_data.value = response?.Drive || []
      base_card.value = response?.Cards || {}
    })
  }

  async function Application(userId) {
    return run(async () => {
      const response = await studentservice.Application(userId)
      application_data.value = response?.Application || []
      base_card.value = response?.Cards || {}
    })
  }

  async function profile(userId) {
    return studentservice.profile(userId)
  }

  async function apply(id, userId) {
    const response = await studentservice.apply(id, userId)
    if (response.status_code === 0) {
      await Drive(userId)
    }
    return response
  }

  async function search(userId, id) {
    return studentservice.search(userId, id)
  }

  async function download(userId) {
    return studentservice.download(userId)
  }

  return {
    placement_data,
    application_data,
    base_card,
    dashboard_data,
    loading,
    dashboard,
    Drive,
    Application,
    profile,
    apply,
    search,
    download,
  }
})

export default studentStore
