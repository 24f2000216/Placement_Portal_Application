import { createRouter, createWebHistory } from 'vue-router'
import useAuthStore from '@/stores/auth'

const routes = [
  {
    path: '/',
    name: 'home',
    component: () => import('@/views/Home.vue'),
    meta: { title: 'Placement Portal' },
  },
  {
    path: '/login',
    name: 'login',
    component: () => import('@/views/Login.vue'),
    meta: { title: 'Sign in', guestOnly: true },
  },
  {
    path: '/register',
    name: 'register',
    component: () => import('@/views/Register.vue'),
    meta: { title: 'Create account', guestOnly: true },
  },
  {
    path: '/admin-dashboard',
    name: 'admin-dashboard',
    component: () => import('@/views/AdminDashboard.vue'),
    meta: { title: 'Admin dashboard', requiresAuth: true, role: 'Admin' },
  },
  {
    path: '/student-dashboard',
    name: 'student-dashboard',
    component: () => import('@/views/StudentDashboard.vue'),
    meta: { title: 'Student dashboard', requiresAuth: true, role: 'Student' },
  },
  {
    path: '/company-dashboard',
    name: 'company-dashboard',
    component: () => import('@/views/CompanyDashboard.vue'),
    meta: { title: 'Company dashboard', requiresAuth: true, role: 'Company' },
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'not-found',
    component: () => import('@/views/NotFound.vue'),
    meta: { title: 'Page not found' },
  },
]

export const dashboardForRole = (role) => {
  if (role === 'Admin') return '/admin-dashboard'
  if (role === 'Student') return '/student-dashboard'
  if (role === 'Company') return '/company-dashboard'
  return '/login'
}

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
  scrollBehavior: () => ({ top: 0 }),
})

router.beforeEach((to) => {
  const auth = useAuthStore()
  const authed = Boolean(auth.token && auth.user)

  if (to.meta.requiresAuth) {
    if (!authed) {
      return { name: 'login', query: { redirect: to.fullPath } }
    }
    if (to.meta.role && auth.user.role !== to.meta.role) {
      return dashboardForRole(auth.user.role)
    }
  }

  if (to.meta.guestOnly && authed) {
    return dashboardForRole(auth.user.role)
  }

  return true
})

router.afterEach((to) => {
  document.title = to.meta.title ? `${to.meta.title} · Placement Portal` : 'Placement Portal'
})

export default router
