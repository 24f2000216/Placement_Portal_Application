<template>
  <div class="page">
    <Alert v-show="alert.message" :alert="alert" @reset="reset"></Alert>

    <div class="login-card">
      <div class="card">
        <h2>Connect With US!</h2>
        <p class="subtitle">Please enter your details</p>

        <form @submit.prevent="handle_register" id="registerform">
          <div v-show="role == 'Student'" class="personal-info">
            <div class="input-group">
              <label for="name">Name</label>
              <input type="text" v-model="student_register_form.name" placeholder="Name">
            </div>

            <div class="input-group">
              <label for="gender">Gender</label>
              <select v-model="student_register_form.gender">
                <option value="Male">Male</option>
                <option value="Female">Female</option>
                <option value="Other">Other</option>
              </select>
            </div>

            <div class="input-group">
              <label for="age">Age</label>
              <input type="number" v-model="student_register_form.age" placeholder="25">
            </div>

            <div class="input-group">
              <label for="state">State</label>
              <input type="text" v-model="student_register_form.state" placeholder="State">
            </div>

            <div class="input-group">
              <label for="city">City</label>
              <input type="text" v-model="student_register_form.city" placeholder="City">
            </div>

            <div class="input-group">
              <label for="pin">PIN Code</label>
              <input type="text" v-model="student_register_form.pin" placeholder="PIN">
            </div>

            <div class="input-group">
              <label for="contact">Contact</label>
              <input type="text" v-model="student_register_form.contact" placeholder="123456789">
            </div>

            <div class="input-group">
              <label for="roll_number">Roll No</label>
              <input type="text" v-model="student_register_form.roll_number" placeholder="871234">
            </div>

            <div class="input-group">
              <label for="batch">Batch</label>
              <input type="text" v-model="student_register_form.batch" placeholder="Mecjinal">
            </div>

            <div class="input-group">
              <label for="branch">Branch</label>
              <input type="text" v-model="student_register_form.branch" placeholder="Mechinal">
            </div>

            <div class="input-group">
              <label for="cgpa">CGPA</label>
              <input type="number" v-model="student_register_form.cgpa" placeholder="85">
            </div>

            <!-- Create account -->
            <div class="input-group">
              <label for="user_name">User Name</label>
              <input type="text" v-model="student_register_form.user_name" placeholder="User Name">
            </div>

            <div class="input-group">
              <label for="email">Email</label>
              <input type="email" v-model="student_register_form.email" placeholder="@gmail.com">
            </div>

            <div class="input-group">
              <label for="password">Password</label>
              <input type="password" v-model="student_register_form.password" placeholder="12345678">
            </div>

            <div class="input-group">
              <label for="github_link">Guthub Link (Optional)</label>
              <input type="text" v-model="student_register_form.github_link">
            </div>

            <div class="input-group">
              <label for="linkedln_link">Linkedln Link (Optional)</label>
              <input type="text" v-model="student_register_form.linkdln_link">
            </div>
          </div>

          <div v-show="role == 'Company'" class="company-info">
            <!-- Now here set do set up company -->
            <!-- Comapny Basic Info -->
            <div v-show="cstep == 0">
              <div class="input-group">
                <label for="company_name">Company Name</label>
                <input type="text" v-model="company_register_form.company_name">
              </div>

              <div class="input-group">
                <label for="email">Email (login)</label>
                <input type="email" v-model="company_register_form.email" placeholder="hr@company.com">
              </div>

              <div class="input-group">
                <label for="company_website">Company Website Link</label>
                <input type="text" v-model="company_register_form.company_website">
              </div>
              <div class="input-group">
                <label for="company_type">Company Type</label>
                <input type="text" v-model="company_register_form.company_type">
              </div>
              <div class="input-group">
                <label for="company_location">Company Headquarters</label>
                <input type="text" v-model="company_register_form.company_location">
              </div>
              <div class="input-group">
                <label for="company_description">About Company</label>
                <input type="text" v-model="company_register_form.company_description">
              </div>
            </div>

            <!-- Comapny HR info -->
            <div v-show="cstep == 1">
              <div class="input-group">
                <label for="company_hr">HR Name</label>
                <input type="text" v-model="company_register_form.company_hr">
              </div>
              <div class="input-group">
                <label for="company_hr_email">HR Email</label>
                <input type="email" v-model="company_register_form.company_hr_email">
              </div>
              <div class="input-group">
                <label for="company_hr_password">Password</label>
                <input type="password" v-model="company_register_form.password">
              </div>
              <div class="input-group">
                <label for="company_hr_contact">Contact Details</label>
                <input type="text" v-model="company_register_form.company_hr_contact">
              </div>
            </div>
          </div>

          <div class="form-footer">
            Already have an account? <router-link to="login">Login</router-link>
          </div>
        </form>

        <div class="forth">
          <div class="left-btn">
            <div v-show="role =='Company'">
              <button v-if="cstep == 1" class="forth-btn" @click="cstep--">Back</button>
              <button v-if="cstep == 0 " class="forth-btn" @click="cstep++">Next</button>
              <button v-if="cstep == 1" form="registerform" :disabled="isloading" type="submit" class="forth-btn">Register</button>
            </div>
            <div v-show="role =='Student'">
               <button form="registerform" :disabled="isloading" type="submit" class="forth-btn">Register</button>
             </div>
           </div>
          <div class="right-btn">
            Registered As : <button @click="roleswitch" class="forth-btn">{{ role }}</button>
          </div>
            
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, resolveComponent } from 'vue'
import authservice  from '@/service/authservice';
import { useRouter } from 'vue-router';
import Alert from '@/components/Alert.vue'


const router =useRouter();
const auth = authservice;
const alert =reactive({
  status_code:'',
  message:''
})
const step = ref(0);
const isloading=ref(false);
const cstep=ref(0);
const role = ref('Student');
const company_register_form = reactive({
  company_name:'',
  email:'',
  company_website:'',
  company_type:'',
  company_location:'',
  company_description:'',
  company_hr:'',
  company_hr_email:'',
  password:'',
  company_hr_contact:'',
  role:'Company'
  

})
const student_register_form = reactive({
  name: '',
  gender: 'Male',
  age: '20',
  contact: '',
  state: '',
  city: '',
  pin: '',
  roll_number: '',
  experience: '0',
  cgpa: '',
  branch: '',
  batch:'',
  user_name: '',
  email: '',
  password: '123456',
  github_link: '',
  linkdln_link: '',
  role:'Student'
});

const nextstep = () => {

  if (step.value < 4) {
    step.value++;
  };

};
const prestep = () => {
  if (step.value > 0) {
    step.value--;
  };
};
const progress = computed(() => {
  const pro = step.value / 4 * 100;

  return pro + '%';
});


const roleswitch = () => {
  if (role.value == 'Student') {
    role.value = 'Company';
  } else {
    role.value = 'Student';
  };
};

async function handle_register(){
  console.log('request function start')
  isloading.value =true;
  try{
    if(role.value == 'Student'){
      const response = await auth.register(student_register_form);
      alert.status_code=response.status_code;
      alert.message=response.message;
      if(response.status_code == 0 ){
        router.push({name:'login',query:{registered:true,role:'Student'}});
      }
    }else{
      const response = await auth.register(company_register_form);
      console.log(response);
      alert.status_code=response.status_code;
      alert.message=response.message;
      if(response.status_code == 0 ){
        router.push({name:'login',query:{registered:true,role:'Company'}});
      }
      
    };
  }catch(error){
    alert.status_code=1;
    alert.message=error.message || 'Registration failed. Please try again.';
    console.log(error);
  }finally{
    isloading.value=false
  }
}

function reset(){
  console.log('action is getting performed')
  alert.status_code='';
  alert.message='';
  return;
}
</script>

<style scoped>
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
  height: 550px;
  width: 850px;
  display: flex;
  background-color: white;
  border-radius: 15px;
  overflow: hidden;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.2), 0 10px 10px -5px rgba(0, 0, 0, 0.1);
}





.card {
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
  height: 2rem;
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
  width: 4rem;
  height: 2rem;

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

form {
  overflow: scroll;
  scrollbar-width: none;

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

.forth {

  display: flex;
  justify-content: space-between;
  align-items: center;

  position: relative;
}

.right-btn {
  font-size: 0.8rem;
  font-weight: 700;

}

.forth-btn {
  margin-left: 5px;
  width: 4rem;
  height: 2rem;
  background-color: #4f46e5;
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  margin-top: 10px;
  margin-right: 5px;
  transition: opacity 0.3s;
  transition: transform 0.3s ease-in-out;
}

.forth-btn:hover {
  transform: scale(1.05);
  opacity: 0.9;
}

.progress {
  margin-top: 3px;

  height: 0.5rem;
  background-color: #4f46e5;
  border-radius: 8px;
  transition: width 0.9 ease;

}

.role {
  margin-right: 5px;



}
</style>