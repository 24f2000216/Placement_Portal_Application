<template>
  <header class="navbar">
    <div class="navbar-left">
      <button
        type="button"
        class="menu-button"
        aria-label="Toggle navigation"
        @click="$emit('toggle-sidebar')"
      >
        <span></span><span></span><span></span>
      </button>
      <div>
        <h1>Welcome back, {{ displayName }}</h1>
        <p>{{ roleLabel }}</p>
      </div>
    </div>

    <form class="search" role="search" @submit.prevent="searching">
      <select v-model="search_key" aria-label="Search category">
        <option v-for="option in searchOptions" :key="option.value" :value="option.value">
          {{ option.label }}
        </option>
      </select>
      <input
        v-model.trim="search"
        type="search"
        :placeholder="placeholder"
        aria-label="Search query"
      />
      <button type="submit" class="search-button" aria-label="Search">
        <img :src="icons.search" alt="" />
      </button>
    </form>
  </header>
</template>

<script setup>
import { computed, ref, watch } from 'vue'
import { icons } from '@/assets/icons'

const props = defineProps({
  role: { type: String, required: true },
  user_name: { type: String, default: '' },
})

const emit = defineEmits(['dosearch', 'toggle-sidebar'])

const optionsByRole = {
  Admin: [
    { value: 'Student', label: 'Student' },
    { value: 'Company', label: 'Company' },
    { value: 'Drive', label: 'Drive' },
    { value: 'Application', label: 'Application' },
  ],
  Company: [
    { value: 'Drive', label: 'Drive' },
    { value: 'Application', label: 'Application' },
  ],
  Student: [{ value: 'Application', label: 'Application' }],
}

const searchOptions = computed(() => optionsByRole[props.role] || [])
const defaultKey = computed(() => searchOptions.value[0]?.value || '')

const search_key = ref(defaultKey.value)
const search = ref('')

watch(
  defaultKey,
  (value) => {
    search_key.value = value
  },
  { immediate: true },
)

const displayName = computed(() => {
  if (!props.user_name) return 'there'
  return props.user_name.split(' ')[0]
})

const roleLabel = computed(() => {
  if (props.role === 'Admin') return 'Placement cell overview'
  if (props.role === 'Company') return 'Recruiter workspace'
  return 'Student workspace'
})

const placeholder = computed(() => {
  if (props.role === 'Student') return 'Search by application id'
  if (search_key.value === 'Application') return 'Search by application id'
  return 'Search records'
})

function searching() {
  if (!search.value) return
  emit('dosearch', { search_key: search_key.value, key: search.value })
}
</script>

<style scoped>
.navbar {
  position: sticky;
  top: 0;
  z-index: 20;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18px;
  padding: 16px 26px;
  background: rgba(255, 255, 255, 0.86);
  backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--slate-200);
}

.navbar-left {
  display: flex;
  align-items: center;
  gap: 12px;
  min-width: 0;
}

h1 {
  font-size: 1.12rem;
  font-weight: 700;
  color: var(--slate-900);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.navbar-left p {
  font-size: 0.78rem;
  color: var(--slate-500);
  margin-top: 2px;
}

.menu-button {
  display: none;
  flex-direction: column;
  gap: 4px;
  border: 1px solid var(--slate-200);
  background: #fff;
  border-radius: 10px;
  padding: 9px 10px;
  cursor: pointer;
}

.menu-button span {
  display: block;
  width: 17px;
  height: 2px;
  border-radius: 2px;
  background: var(--slate-600);
}

.search {
  display: flex;
  align-items: center;
  gap: 4px;
  background: var(--slate-50);
  border: 1px solid var(--slate-200);
  border-radius: 13px;
  padding: 4px;
  max-width: 430px;
  width: 100%;
}

.search select {
  border: none;
  background: transparent;
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--slate-600);
  padding: 8px 6px;
  cursor: pointer;
  outline: none;
}

.search input {
  flex: 1;
  min-width: 0;
  border: none;
  background: transparent;
  padding: 8px 10px;
  font-size: 0.86rem;
  color: var(--slate-700);
  outline: none;
}

.search-button {
  border: none;
  background: var(--brand-600);
  border-radius: 10px;
  width: 34px;
  height: 34px;
  display: grid;
  place-items: center;
  cursor: pointer;
  flex-shrink: 0;
  transition: background 0.18s ease;
}

.search-button:hover {
  background: var(--brand-700);
}

.search-button img {
  width: 16px;
  height: 16px;
  filter: invert(100%);
}

@media (max-width: 900px) {
  .menu-button {
    display: flex;
  }

  .navbar {
    padding: 14px 16px;
  }

  .search {
    max-width: 320px;
  }
}

@media (max-width: 680px) {
  .navbar {
    flex-direction: column;
    align-items: stretch;
    gap: 12px;
  }

  .search {
    max-width: none;
  }
}
</style>
