<template>
  <div class="page">
    <Alert v-show="alert.message" :alert="alert" @reset="reset"></Alert>
  <div class="login-card">
    
    <div class="card-left">
      <div class="overlay-text">Placement Portal</div>
      <div class="img-container">
       
      </div>
    </div>

    <div class="card-right">
      <h2>Welcome Back</h2>
      <p class="subtitle">Please enter your details</p>
      
      <form @submit.prevent="login">
        <div class="input-group">
          <label for="email">Email Address</label>
          <input v-model="email" type="email"  placeholder="Enter Email">
        </div>

        <div class="input-group">
          <label for="password">Password</label>
          <input v-model="password" type="password" id="password" placeholder="...">
        </div>

        <button  class="submit-btn">Sign In</button>
      </form>
      
      <div class="form-footer">
        Don't have an account? <router-link to="/register">Register</router-link>
      </div>
    </div>

  </div>
</div>
</template>
<script setup>
import {computed,reactive,ref,onMounted} from 'vue'
import { useRoute,useRouter } from 'vue-router'
import Alert from '@/components/Alert.vue'
import useAuthStore from '@/stores/auth';
const route =useRoute();
const router = useRouter()
const auth=useAuthStore();
const email=ref('');
const password=ref('');
const alert =reactive({
  status_code:'',
  message:''
});
const isloading=ref(false);

async function login(){
  isloading.value=true
  const response = await auth.login({'email':email.value,'password':password.value});
  console.log('inlogin form')
  console.log(response);
  if (response.status_code == 1){
   alert.status_code=response.status_code;
   alert.message=response.message
  }else{
   if( response.User.role == 'Admin'){
     router.push('admin-dashboard');
   }else if(response.User.role == 'Student'){
     router.push('student-dashboard');
   }else{
     router.push('company-dashboard')
   }
  }

  isloading.value=false;


}
function reset(){
  console.log('action is getting performed')
  alert.status_code=ref(null);
  alert.message=ref(null);
  return;
}
onMounted(() => {
  if (route.query.registered == 'true') {
    if(route.query.role == 'Student'){
      alert.status_code=0;
      alert.message='Student Registered Sucessfully';
    }else{
      alert.status_code=0;
      alert.message='Please Wait Till we Verified Your Details'

    }
  }
});
</script>
<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
  font-family: 'Segoe UI', Roboto, sans-serif;
}

.page {
  height: 100vh;
  width:100vw;
  display: flex;
  flex-direction: column;
  justify-content: space-around;
  align-items: center;
  position:relative;
  
  background: linear-gradient(to bottom, #1e293b 50%, #f1f5f9 50%);
}

.login-card {
  height: 500px;
  width: 850px;
  display: flex; 
  background-color: white;
  border-radius: 15px;
  overflow: hidden;
  
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.2), 0 10px 10px -5px rgba(0, 0, 0, 0.1);
}


.card-left {

  background: linear-gradient(135deg, #4f46e5, #3730a3);
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  color: white;
  padding: 40px;
}

.overlay-text {
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 20px;
}

.img-container img {
  width: 100%;
  max-width: 250px;
  border-radius: 10px;
  
  filter: drop-shadow(0 10px 8px rgba(0,0,0,0.2));
}


.card-right {
  flex: 1; 
  padding: 50px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

h2 {
  color: #1e293b;
  font-size: 1.8rem;
  margin-bottom: 5px;
}

.subtitle {
  color: #64748b;
  margin-bottom: 30px;
  font-size: 0.9rem;
}

.input-group {
  margin-bottom: 20px;
}

label {
  display: block;
  font-size: 0.85rem;
  font-weight: 600;
  color: #475569;
  margin-bottom: 8px;
}

input {
  width: 100%;
  padding: 12px;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  outline: none;
  transition: border 0.3s;
}

input:focus {
  border-color: #4f46e5;
  background-color: #f8fafc;
}

.submit-btn {
  width: 100%;
   height:2rem;
  background-color: #4f46e5;
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  margin-top: 10px;
  transition: opacity 0.3s;
}

.submit-btn:hover {
  opacity: 0.9;
}

.form-footer {
  margin-top: 20px;
  text-align: center;
  font-size: 0.85rem;
  color: #64748b;
}

.form-footer a {
  color: #4f46e5;
  text-decoration: none;
  font-weight: 600;
}
</style>