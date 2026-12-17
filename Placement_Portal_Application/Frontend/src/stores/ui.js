import { ref } from 'vue'
import { defineStore } from 'pinia'

let nextId = 1

const useUiStore = defineStore('ui', () => {
  const toasts = ref([])

  function dismiss(id) {
    toasts.value = toasts.value.filter((toast) => toast.id !== id)
  }

  function notify(message, type = 'info') {
    if (!message) return
    const id = nextId++
    toasts.value.push({ id, message, type })
    window.setTimeout(() => dismiss(id), 3600)
  }

  const success = (message) => notify(message, 'success')
  const error = (message) => notify(message, 'error')
  const info = (message) => notify(message, 'info')

  return { toasts, notify, success, error, info, dismiss }
})

export default useUiStore
