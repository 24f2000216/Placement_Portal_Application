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
            <defaultinfo
              :record="record"
              :record_for="current"
              @reject_drive="rejected"
              @verify_drive="verify"
              @download="download"
              @openupper="openupper"
              @block="block"
            ></defaultinfo>
          </div>
        </div>
      </div>

      <div v-if="upper" class="form-overlay" @click.self="removeupper">
        <Form
          :info="upper_info"
          :form="form"
          :upper="upper"
          @verify_company="verify"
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
import defaultinfo from '@/components/defaultinfo.vue'
import chart from '@/components/chart.vue'
import Form from '@/components/Form.vue'
import { icons } from '@/assets/icons'
import { useRouter } from 'vue-router'
import adminStore from '@/stores/admin_store.js'
import useAuthStore from '@/stores/auth'
import useUiStore from '@/stores/ui'

const admin = adminStore()
const router = useRouter()
const auth = useAuthStore()
const ui = useUiStore()

const user = computed(() => auth.user)
const role = computed(() => (user.value ? user.value.role : null))
const current = ref('Dashboard')
const upper = ref(null)
const upper_info = ref(null)
const form = ref(false)
const sidebarOpen = ref(window.innerWidth > 900)
const isMobile = ref(window.innerWidth <= 900)

const sidebar_info = [
  { name: 'Dashboard', key: 'Dashboard', iconPath: icons.dashboard },
  { name: 'Student', key: 'Student', iconPath: icons.students },
  { name: 'Company', key: 'Company', iconPath: icons.companies },
  { name: 'Drive', key: 'Drive', iconPath: icons.drives },
  { name: 'Application', key: 'Application', iconPath: icons.applications }
]

const get_data = async (tab) => {
  if (tab === 'Student') {
    await admin.student()
  } else if (tab === 'Dashboard') {
    await admin.dashboard()
  } else if (tab === 'Company') {
    await admin.company()
  } else if (tab === 'Drive') {
    await admin.drive()
  } else if (tab === 'Application') {
    await admin.application()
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

// Keep the tab-driven navigation in sync with the URL-agnostic sidebar.
function changemain(data) {
  current.value = data.key || data.name
}

function openProfile() {
  ui.info(`Signed in as ${auth.user?.name ?? 'Admin'} (${auth.user?.role ?? 'Admin'})`)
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

const record = computed(() => {
  if (current.value === 'Student') {
    return admin.students_data
  } else if (current.value === 'Dashboard') {
    return admin.dashboard_data
  } else if (current.value === 'Company') {
    return admin.companies_data
  } else if (current.value === 'Drive') {
    return admin.drives_data
  }
  return admin.applications_data
})

const base_card = computed(() => admin.base_card)

async function verify(info) {
  const response = await admin.verify(info['id'], info['key'])
  if (response.status_code === 0) {
    if (info['key'] === 'Company') {
      info['info']['Verified'] = true
      ui.success('Company verified')
    } else {
      info['info']['Status'] = 'accepted'
      ui.success('Drive approved')
    }
    removeupper()
  } else {
    ui.error(response.message || 'Verification failed')
  }
}

async function rejected(info) {
  const response = await admin.rejected(info['id'])
  if (response.status_code === 0) {
    info['info']['Status'] = 'rejected'
    ui.success('Drive rejected')
    removeupper()
  } else {
    ui.error(response.message || 'Rejection failed')
  }
}

async function search(data) {
  try {
    const response = await admin.search(data['search_key'], data['key'])
    if (response.status_code === 0) {
      upper.value = data['search_key']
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

async function download(key) {
  try {
    await admin.download(key)
    ui.success('Export downloaded')
  } catch (error) {
    ui.error('Export failed')
    console.error(error)
  }
}

async function block(data) {
  const response = await admin.block(data.id, data.role)
  if (response.status_code === 0) {
    ui.success(`${data.role} ${data.role === 'Student' ? 'student' : 'company'} updated`)
    await (data.role === 'Student' ? admin.student() : admin.company())
  } else {
    ui.error(response.message || 'Action failed')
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
  .shell {
    position: relative;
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
  .form-overlay > Form,
  .form-overlay > div {
    width: 100%;
    max-width: 100%;
    height: auto;
    max-height: 85vh;
    overflow: auto;
  }
}
</style>
