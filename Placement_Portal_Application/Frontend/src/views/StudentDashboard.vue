<template>
  <div class="body">
    <sidebar
      :info="sidebar_info"
      :current="current"
      :user_name="user.name"
      :user_role="user.role"
      :open="sidebarOpen"
      @changemain="changemain"
      @profile="openProfile"
    ></sidebar>

    <div class="shell">
      <Navbar
        :role="user.role"
        :user_name="user.name"
        @dosearch="search"
        @toggle-sidebar="toggleSidebar"
      ></Navbar>

      <div class="content">
        <div class="basecard">
          <basecard :cards="base_card" :current="current" :role="role"></basecard>
        </div>

        <div class="chart" v-if="current === 'Dashboard'">
          <chart :data="record" :role="role"></chart>
        </div>

        <div class="table-area">
          <div v-if="current !== 'Dashboard'">
            <student_defaultinfo
              :record="record || []"
              :record_for="current"
              @apply="apply"
              @download="download"
              @openupper="openupper"
            ></student_defaultinfo>
          </div>
        </div>
      </div>

      <div v-if="upper" class="form-overlay" @click.self="removeupper">
        <Form
          :info="upper_info"
          :form="form"
          :upper="upper"
          @apply="apply"
          @removeupper="removeupper"
        ></Form>
      </div>

      <div v-if="sidebarOpen && isMobile" class="sidebar-backdrop" @click="toggleSidebar"></div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch, onMounted } from 'vue'
import Sidebar from '@/components/sidebar.vue'
import Navbar from '@/components/Navbar.vue'
import basecard from '@/components/basecard.vue'
import student_defaultinfo from '@/components/student_defaultinfo.vue'
import chart from '@/components/chart.vue'
import Form from '@/components/Form.vue'
import { icons } from '@/assets/icons'
import useAuthStore from '@/stores/auth'
import studentstore from '@/stores/student_store'
import useUiStore from '@/stores/ui'

const auth = useAuthStore()
const user = computed(() => auth.user)
const role = computed(() => (user.value ? user.value.role : null))
const form = ref(false)
const student = studentstore()
const ui = useUiStore()

const current = ref('Dashboard')
const upper = ref(null)
const upper_info = ref(null)
const sidebarOpen = ref(window.innerWidth > 900)
const isMobile = ref(window.innerWidth <= 900)

const sidebar_info = [
  { name: 'Dashboard', key: 'Dashboard', iconPath: icons.dashboard },
  { name: 'Placement Drive', key: 'drive', iconPath: icons.drives },
  { name: 'My Application', key: 'application', iconPath: icons.applications }
]

const get_data = async (tab) => {
  if (tab === 'Dashboard') {
    await student.dashboard(user.value.id)
  } else if (tab === 'drive') {
    await student.Drive(user.value.id)
  } else {
    await student.Application(user.value.id)
  }
}

onMounted(async () => {
  try {
    await get_data(current.value)
  } catch (error) {
    ui.error('Failed to load dashboard data')
    console.error(error)
  }
})

watch(current, (tab) => {
  get_data(tab)
})

function changemain(data) {
  current.value = data.key || data.name
}

function openupper(data) {
  upper_info.value = data.info
  upper.value = data.tab === 'drive' ? 'Drive' : data.tab
  form.value = false
}

function removeupper() {
  upper.value = null
  upper_info.value = null
  form.value = false
}

function toggleSidebar() {
  sidebarOpen.value = !sidebarOpen.value
}

async function openProfile() {
  try {
    const data = await student.profile(user.value.id)
    upper_info.value = data?.data ?? data
    upper.value = 'student_profile'
    form.value = false
  } catch (error) {
    ui.error('Unable to load profile')
    console.error(error)
  }
}

const record = computed(() => {
  if (current.value === 'Dashboard') {
    return student.dashboard_data
  } else if (current.value === 'drive') {
    return student.placement_data
  } else if (current.value === 'application') {
    return student.application_data
  }
  return null
})

const base_card = computed(() => student.base_card)

async function apply(id) {
  const response = await student.apply(id, user.value.id)
  if (response.status_code === 0) {
    ui.success('Application submitted')
    await student.Drive(user.value.id)
  } else {
    ui.error(response.message || 'Apply failed')
  }
}

async function search(data) {
  try {
    const response = await student.search(user.value.id, data['key'])
    if (response.status_code === 0) {
      upper.value = 'Application'
      upper_info.value = response.data
      form.value = false
    } else {
      upper.value = 'search'
      upper_info.value = { message: 'Not Found' }
      form.value = false
    }
  } catch (error) {
    upper.value = 'search'
    upper_info.value = { message: 'Not Found' }
    form.value = false
    ui.error('Search failed')
    console.error(error)
  }
}

async function download() {
  try {
    await student.download(user.value.id)
    ui.success('Export downloaded')
  } catch (error) {
    ui.error('Export failed')
    console.error(error)
  }
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

.body {
  height: 100vh;
  width: 100vw;
  display: flex;
  overflow: hidden;
}

.shell {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-width: 0;
  position: relative;
  background: var(--slate-50);
}

.content {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.navbar {
  flex-shrink: 0;
}

.basecard {
  flex-shrink: 0;
}

.chart {
  flex-shrink: 0;
  width: 100%;
}

.table-area {
  flex: 1;
  min-height: 0;
}

.form-overlay {
  position: fixed;
  inset: 0;
  z-index: 400;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(15, 23, 42, 0.35);
  backdrop-filter: blur(4px);
}

.sidebar-backdrop {
  position: fixed;
  inset: 0;
  z-index: 55;
  background: rgba(15, 23, 42, 0.3);
}

@media (max-width: 900px) {
  .body {
    overflow: hidden;
  }
  .content {
    padding: 16px;
  }
  .form-overlay {
    align-items: flex-start;
    padding-top: 80px;
    padding-left: 16px;
    padding-right: 16px;
    justify-content: flex-start;
  }
  .form-overlay > div {
    width: 100%;
    max-width: 100%;
    height: auto;
    max-height: 85vh;
    overflow: auto;
  }
}
</style>
