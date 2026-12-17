import { computed, ref } from 'vue'
import { defineStore } from 'pinia'
import authservice from '@/service/authservice.js'

function readStoredUser() {
  const raw = localStorage.getItem('user')
  if (!raw || raw === 'undefined' || raw === 'null') return null
  try {
    return JSON.parse(raw)
  } catch {
    return null
  }
}

const useAuthStore = defineStore('auth', () => {
  const user = ref(readStoredUser())
  const token = ref(localStorage.getItem('token') || null)

  const isAuthenticated = computed(() => Boolean(token.value && user.value))
  const role = computed(() => user.value?.role || null)

  function persist() {
    localStorage.setItem('token', token.value)
    localStorage.setItem('user', JSON.stringify(user.value))
  }

  function clear() {
    user.value = null
    token.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('user')
  }

  async function register(data) {
    return authservice.register(data)
  }

  async function login(credentials) {
    const data = await authservice.login(credentials)
    if (data.status_code !== 0) {
      return data
    }
    token.value = data.token
    user.value = data.User
    persist()
    return data
  }

  async function logout() {
    const current = user.value
    const hasToken = Boolean(token.value && current?.id && current?.role)
    if (hasToken) {
      try {
        // Revoke while the Authorization header is still attached.
        await authservice.logout(current.id, current.role)
      } catch {
        // A failed revoke should not block local logout.
      }
    }
    clear()
    return { status_code: 0 }
  }

  return { user, token, isAuthenticated, role, login, register, logout, clear }
})

export default useAuthStore
