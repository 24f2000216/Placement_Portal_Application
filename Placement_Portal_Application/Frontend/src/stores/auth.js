import { reactive,ref, computed } from 'vue'
import { defineStore } from 'pinia'
import  authservice from '@/service/authservice.js'

const useAuthStore = defineStore('auth', () => {
  //satte variable fo teh auth 
  const user =ref(localStorage.getItem('user') != "undefined" ? JSON.parse(localStorage.getItem('user')) : null);
  const token = ref(localStorage.getItem('token') || null);

  const isAuthenticated = computed(() => !!token.value);

  //api acall for login
  async function register(data){
    try{
      const response = await authservice.register(data)
      
      return response.data;
    }catch(error){
      console.log(error);
      throw error;
    }
    
    
  };
  async function login(credentials){
    try{
      const response = await authservice.login(credentials);
      token.value=response.data.token;
      user.value=response.data.User;
      console.log('login is working here');
      console.log(response.data.token,response.data.User);
      console.log(token.value,user.value);

      //store credential in local storage
      localStorage.setItem('token',token.value);
      localStorage.setItem('user',JSON.stringify(user.value));
      
      if (response.status_code == 0){
        if(response.User.role == 'Student'){
          return {'status_code':response.data.status_code,'role':response.data.user.role,'user':response.data.user};
          
        }else if(response.User.role == 'Company'){
          return {'status_code':response.data.status_code,'role':response.data.user.role,'user':response.data.user};
    
        }else if(response.User.role == 'Admin'){
          return {'status_code':response.data.status_code,'role':response.data.user.role,'user':response.data.user};
        }else{
          return {'status_code':response.data.status_code,'message':'Something Went Wrong Try Again'}
        }
      }else{
       return response.data;
      }

    }catch(error){
      console.log(error);
      throw error;
    }
    
  };
  function logout(id){
    user.value=null;
    token.value=null;
    localStorage.removeItem('token');
  }
  return {user,token,isAuthenticated,login,register,logout}


})

export default useAuthStore 
