<template>
  <aside class="sidebar-container">
    <div class="sidebar-logo">
      <div class="logo-box">
        <img class="log" src="/src/assets/icons/library.svg">
      </div>
      <h2 class="brand-text">P<span>.Portal</span></h2>
    </div>

    <nav class="sidebar-nav">



      <ul class="nav-list">
        <li class="nav-item">
          <div class="nav-label">
             <div v-for="item in info">
            <div class="nav-link" @click="$emit('changemain',item)">
             
                
                <img :src="item.path" class="nav-icon"></img>
                <span class="nav-label">{{ item.name }}</span>
              </div>
            </div>

          </div>
        </li>
      </ul>

    </nav>

    <div class="sidebar-footer">
      <div class="user-card">
        
        <img src="/src/assets/icons/circle-user.svg">
        <div class="user-info">
          <button class="profile" @click="profile()">
            <p class="user-name">{{ user_name }}</p>
          <p class="user-role">{{ user_role }}</p>
          </button>
        </div>
      </div>
      <button @click="logout()" class="logout-button">
        <span>Logout</span>
      </button>
    </div>
  </aside>
</template>
<script setup>
import { defineProps,defineEmits, queuePostFlushCb} from 'vue';
import useAuthStore from '@/stores/auth';
const auth=useAuthStore();
const props = defineProps({
  info: {
    type: Array,
    required: true
  },
  user_name:{
    type:String,
    required:true
  },
  user_role:{
    type:String,
    required:true
  }

});
const emit=defineEmits(['profile','changemain']);
const current = props.info[0];
function profile(){
  emit('profile')
}

async function logout(){
  console.log('logout is working');
  console.log(auth.user.id,auth.user.role)
  const resposne = auth.logout(auth.user.id,auth.user.role)
  return;
}
</script>
<style scoped>

.sidebar-container {
  width: 260px;
  height: 100vh;
  background-color: #ffffff;
  display: flex;
  flex-direction: column;
  border-right: 1px solid #e2e8f0;
  position: sticky;
  top: 0;
  padding: 20px 0;
}


.sidebar-logo {
  padding: 0 24px 30px;
  display: flex;
  align-items: center;
  gap: 12px;
}

.logo-box {
  background: #4f46e5;
  color: white;
  padding: 8px;
  border-radius: 10px;
  display: flex;
}

.brand-text {
  font-size: 1.25rem;
  font-weight: 700;
  color: #1e293b;
  margin: 0;
}

.brand-text span {
  color: #4f46e5;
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
  color: #64748b;
  font-weight: 500;
  border-radius: 12px;
  margin-bottom: 8px;
  transition: all 0.2s ease;
  cursor: pointer;
}

.nav-link:hover {
  background-color: #f1f5f9;
  color: #4f46e5;
}


.active-link {
  background-color: #eef2ff;
  color: #4f46e5;
}

.nav-icon {
  height:2rem;
  
}


.sidebar-footer {
  padding: 20px 16px;
  border-top: 1px solid #f1f5f9;
}

.user-card {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background: #f8fafc;
  border-radius: 12px;
  margin-bottom: 12px;
}


.user-name {
  font-size: 0.85rem;
  font-weight: 600;
  margin: 0;
  color: #1e293b;
}

.user-role {
  font-size: 0.75rem;
  color: #94a3b8;
  margin: 0;
}

.logout-button {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 10px;
  border: 1px solid #fee2e2;
  background: #fef2f2;
  color: #ef4444;
  border-radius: 10px;
  cursor: pointer;
  font-weight: 600;
  transition: background 0.2s;
}

.logout-button:hover {
  background: #fee2e2;
}
.log{
  filter: invert(100%);
}
.profile{
  background-color: transparent;
  border: none;
  cursor: pointer;
}
</style>