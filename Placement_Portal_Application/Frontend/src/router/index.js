import { createRouter, createWebHistory } from 'vue-router'
import useAuthStore from '@/stores/auth'
const routes =[
  {
    path:'/',
    name:'home',
    component: () => import('@/views/Home.vue')
  },
  {
    path:'/login',
    name:'login',
    component: () => import('@/views/Login.vue')
  },
  {
    path:'/register',
    name:'register',
    component: () => import('@/views/Register.vue')
  },
  {
    path:'/admin-dashboard',
    name:'admin-dashboard',
    component: () => import('@/views/AdminDashboard.vue')
  },
   {
    path:'/student-dashboard',
    name:'student-dashboard',
    component: () => import('@/views/StudentDashboard.vue')
  },
   {
    path:'/company-dashboard',
    name:'company-dashboard',
    component: () => import('@/views/CompanyDashboard.vue')
  }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: routes,
})

router.beforeEach((to,from,next) =>{
  try{
    const auth = useAuthStore();
    const token=auth.token;
    const user=auth.user;

  if((to.path.startsWith('/admin-dashboard') && user.role != 'Admin') || (to.path.startsWith('/student-dashboard') && user.role != 'Student')|| (to.path.startsWith('/commpany-dashboard') && user.role != 'Company')){
    return next('/login');
  };
  next();
  }catch(error)
{
  console.log(error);
}})
export default router
