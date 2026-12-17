<template>
  <aside :class="['sidebar-container', { 'sidebar-closed': !open }]">
    <div class="sidebar-logo">
      <div class="logo-box">
        <img class="log" src="/src/assets/icons/library.svg" alt="Portal logo" />
      </div>
      <h2 class="brand-text" v-if="open">P<span>.Portal</span></h2>
    </div>

    <nav class="sidebar-nav">
      <ul class="nav-list">
        <li class="nav-item" v-for="item in navItems" :key="item.key">
          <button
            class="nav-link"
            :class="[{ active: isActive(item.key) }, !open ? 'nav-link-compact' : '']"
            type="button"
            @click="selectItem(item)"
          >
            <img :src="item.iconPath" class="nav-icon" :alt="item.name" />
            <span class="nav-label" v-if="open">{{ item.name }}</span>
          </button>
        </li>
      </ul>
    </nav>

    <div class="sidebar-footer">
      <div class="user-card">
        <img src="/src/assets/icons/circle-user.svg" alt="User" />
        <div class="user-info">
          <button class="profile" type="button" @click="emit('profile')">
            <p class="user-name" v-if="open">{{ user_name }}</p>
            <p class="user-role" v-if="open">{{ user_role }}</p>
          </button>
        </div>
      </div>
      <button @click="handleLogout()" class="logout-button">
        <span v-if="open">Logout</span>
        <img v-else src="/src/assets/icons/x.svg" alt="Logout" class="nav-icon" />
      </button>
    </div>
  </aside>
</template>

<script setup>
import { computed } from 'vue'
import useAuthStore from '@/stores/auth'
import { useRouter } from 'vue-router'
import { icons } from '@/assets/icons'

const props = defineProps({
  info: {
    type: Array,
    default: () => []
  },
  current: {
    type: String,
    default: 'Dashboard'
  },
  user_name: {
    type: String,
    default: ''
  },
  user_role: {
    type: String,
    default: ''
  },
  open: {
    type: Boolean,
    default: true
  }
})

const emit = defineEmits(['changemain', 'profile', 'update:open'])

const router = useRouter()
const auth = useAuthStore()

// Role-based fallback nav when the parent does not supply `info`.
const roleNav = computed(() => {
  const base = [
    { key: 'Dashboard', name: 'Dashboard', iconPath: icons.dashboard }
  ]
  if (props.user_role === 'Admin') {
    base.push(
      { key: 'Student', name: 'Students', iconPath: icons.students },
      { key: 'Company', name: 'Companies', iconPath: icons.companies },
      { key: 'Drive', name: 'Drives', iconPath: icons.drives },
      { key: 'Application', name: 'Applications', iconPath: icons.applications }
    )
  } else if (props.user_role === 'Company') {
    base.push(
      { key: 'Drive', name: 'Placement Drive', iconPath: icons.drives },
      { key: 'Application', name: 'Applications', iconPath: icons.applications }
    )
  } else if (props.user_role === 'Student') {
    base.push(
      { key: 'drive', name: 'Placement Drive', iconPath: icons.drives },
      { key: 'application', name: 'My Application', iconPath: icons.applications }
    )
  }
  return base
})

const navItems = computed(() => {
  if (props.info && props.info.length > 0) {
    return props.info.map((item) => ({
      key: item.key || item.name,
      name: item.name,
      iconPath: item.iconPath || icons.dashboard
    }))
  }
  return roleNav.value
})

const isActive = (key) => String(key) === String(props.current)

function selectItem(item) {
  emit('changemain', { name: item.name, key: item.key })
}

async function handleLogout() {
  const res = await auth.logout()
  if (res.status_code === 0) {
    router.push('/login')
  } else {
    router.push('/login')
  }
}
</script>

<style scoped>
.sidebar-container {
  width: 260px;
  height: 100vh;
  background-color: #ffffff;
  display: flex;
  flex-direction: column;
  border-right: 1px solid var(--slate-200);
  position: sticky;
  top: 0;
  padding: 20px 0;
  z-index: 60;
  transform: translateX(0);
  transition: transform 0.28s ease, width 0.28s ease;
}

.sidebar-container.sidebar-closed {
  width: 72px;
}

.sidebar-logo {
  padding: 0 24px 30px;
  display: flex;
  align-items: center;
  gap: 12px;
}

.logo-box {
  background: var(--brand-600);
  color: #fff;
  padding: 8px;
  border-radius: var(--radius-sm);
  display: flex;
}

.brand-text {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--slate-800);
  margin: 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.brand-text span {
  color: var(--brand-600);
}

.sidebar-nav {
  flex: 1;
  padding: 0 16px;
}

.nav-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.nav-link {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  text-decoration: none;
  color: var(--slate-600);
  font-weight: 500;
  border-radius: var(--radius);
  margin-bottom: 8px;
  transition: all 0.2s ease;
  cursor: pointer;
  text-align: left;
  width: 100%;
  border: none;
  background: transparent;
  font-family: inherit;
  font-size: 0.9rem;
}

.nav-link:hover {
  background-color: var(--slate-100);
  color: var(--brand-600);
}

.nav-link.active {
  background-color: var(--brand-50);
  color: var(--brand-600);
}

.nav-link-compact {
  padding: 12px;
  justify-content: center;
}

.nav-link-compact .nav-label {
  display: none;
}

.nav-icon {
  height: 2rem;
  width: 2rem;
  flex-shrink: 0;
  color: var(--slate-500);
}

.sidebar-footer {
  padding: 20px 16px;
  border-top: 1px solid var(--slate-200);
  flex-shrink: 0;
}

.user-card {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background: var(--slate-50);
  border-radius: var(--radius-lg);
  margin-bottom: 12px;
}

.user-name {
  font-size: 0.85rem;
  font-weight: 600;
  margin: 0;
  color: var(--slate-800);
  margin: 0;
}

.user-role {
  font-size: 0.75rem;
  color: var(--slate-400);
  margin: 0;
}

.logout-button {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 10px;
  border: 1px solid var(--red-100);
  background: var(--red-50);
  color: var(--red-600);
  border-radius: var(--radius);
  cursor: pointer;
  font-weight: 600;
  transition: background 0.2s;
  border: none;
  background: transparent;
  color: var(--slate-500);
  font-size: 0.9rem;
}

.logout-button:hover {
  background: var(--slate-100);
  color: var(--slate-900);
}

.log {
  filter: invert(1);
}

.sidebar-toggle {
  position: absolute;
  left: 50%;
  bottom: 16px;
  transform: translateX(-50%);
  width: 40px;
  height: 40px;
  border-radius: 50%;
  border: 1px solid var(--slate-200);
  background: #fff;
  box-shadow: var(--shadow-md);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.sidebar-toggle:hover {
  background: var(--slate-50);
}

/* Mobile: slide the sidebar off-screen */
@media (max-width: 900px) {
  .sidebar-container {
    position: fixed;
    top: 0;
    left: 0;
    height: 100vh;
    z-index: 60;
    transform: translateX(-105%);
  }

  .sidebar-container:not(.sidebar-closed) {
    transform: translateX(0);
  }

  .sidebar-container.sidebar-closed {
    transform: translateX(-105%);
  }
}
</style>
