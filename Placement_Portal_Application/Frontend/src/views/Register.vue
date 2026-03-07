<template>
  
  <div class="page">
    <Alert v-show="alert.message" :alert="alert" @reset="reset"></Alert>
   
    <div class="login-card">

      <div class="card">
        <h2>Connect With US!</h2>
        <p class="subtitle">Please enter your details</p>

        <form @submit.prevent="handle_register" id="registerform">
          <div v-show="role == 'Student'">
            <!-- personal info -->
            <div v-if="step == 0" class="personal-info">
              <div class="input-group">
                <label for="name">Name</label>
                <input type="text" v-model="student_register_form.name" placeholder="Name">
              </div>

              <div class="input-group">
                <label for="gender">Gender</label>
                <input type="bool" v-model="student_register_form.gender"  placeholder="Male">
              </div>


              <div class="input-group">
                <label for="age">Age</label>
                <input type="number" v-model="student_register_form.age"  placeholder="25">
              </div>

              <div class="input-group">
                <label for="contact">Contact</label>
                <input type="number" v-model="student_register_form.contact"  placeholder="123456789">
              </div>
            </div>

            <!-- Locality -->
            <div v-if="step == 1" class="locality">
              <div class="input-group">
                <label for="state">State</label>
                <input type="text" v-model="student_register_form.state"  placeholder="Punjba">
              </div>

              <div class="input-group">
                <label for="city">City</label>
                <input type="text" v-model="student_register_form.city"  placeholder="Mukerian">
              </div>

              <div class="input-group">
                <label for="pin">PIN</label>
                <input type="number" v-model="student_register_form.pin"  placeholder="123456">
              </div>
            </div>


            <!-- Academics -->
            <div v-if="step == 2" class="academics">
              <div class="input-group">
                <label for="roll_number">Roll No</label>
                <input type="number" v-model="student_register_form.roll_number" placeholder="871234">
              </div>
              <div class="input-group">
                <label for="batch">Batch</label>
                <input type="text" v-model="student_register_form.batch"  placeholder="Mecjinal">
              </div>

              <div class="input-group">
                <label for="branch">Branch</label>
                <input type="text" v-model="student_register_form.branch"  placeholder="Mechinal">
              </div>

              <div class="input-group">
                <label for="cgpa">CGPA</label>
                <input type="number" v-model="student_register_form.cgpa" placeholder="85">
              </div>
            </div>

            <!-- Create account -->
            <div v-if="step == 3" class="account">
              <div class="input-group">
                <label for="user_name">User Name</label>
                <input type="text" v-model="student_register_form.user_name"  placeholder="User Name">
              </div>

              <div class="input-group">
                <label for="email">Email</label>
                <input type="email" v-model="student_register_form.email" placeholder="@gmail.com">
              </div>

              <div class="input-group">
                <label for="password">Password</label>
                <input type="password" v-model="student_register_form.password"  placeholder="12345678">
              </div>

              <div class="input-group">
                <label for="github_link">Guthub Link (Optional)</label>
                <input type="text" v-model="student_register_form.github_link" >
              </div>

              <div class="input-group">
                <label for="linkedln_link">Linkedln Link (Optional)</label>
                <input type="text" v-model="student_register_form.linkdln_link" >
              </div>
            </div>


          </div>
          <div v-show="role == 'Company'">
            <!-- Now here set do set up company -->
            <!-- Comapny Basic Info -->
            <div v-if="cstep == 0">
              <div class="input-group">
                <label for="company_name">Company Name</label>
                <input type="text" v-model="company_register_form.company_name">
              </div>

              <div class="input-group">
                <label for="comapny_wesite">Comapny Wesite Link</label>
                <input type="text" v-model="company_register_form.company_website" >
              </div>
              <div class="input-group">
                <label for="comapny_type">Comapny Type</label>
                <input type="text" v-model="company_register_form.company_type" >
              </div>
              <div class="input-group">
                <label for="comapny_location">Comapny HeadQuaters</label>
                <input type="text" v-model="company_register_form.company_location" >
              </div>
              <div class="input-group">
                <label for="comapny_description">About Company</label>
                <input type="text" v-model="company_register_form.company_description" >
              </div>
            </div>

            <!-- comapny hr info tehe one do recrument -->
            <div v-if="cstep == 1">
              <div class="input-group">
                <label for="comapny_hr">HR Name</label>
                <input type="text" v-model="company_register_form.company_hr" >
              </div>
              <div class="input-group">
                <label for="comapny_hr_email">HR Email</label>
                <input type="text" v-model="company_register_form.email" >
              </div>
              <div class="input-group">
                <label for="comapny_hr_email">Password</label>
                <input type="text" v-model="company_register_form.password" >
              </div>
              <div class="input-group">
                <label for="comapny_hr_contact">Contact Deatils</label>
                <input type="text" v-model="company_register_form.company_hr_contact" >
              </div>

            </div>
          </div>
          
        </form>
         <div  class="forth">
          <div class="left-btn">
            <div v-show="role =='Company'">
              <button v-if="cstep == 1" class="forth-btn" @click="cstep--">Back</button>
              <button v-if="cstep == 0 " class="forth-btn" @click="cstep++">Next</button>
              <button v-if="cstep == 1" form="registerform" :disabled="isloading" type="submit" class="forth-btn">Sign In</button>
            </div>
            <div v-show="role =='Student'">
               <button v-if="step != 0 " class="forth-btn" @click="prestep">Back</button>
              <button v-if="step != 3" class="forth-btn" @click="nextstep">Next</button>
              <button v-if="step == 3" form="registerform" type="submit" class="forth-btn">Sign In</button>
          
            </div>
          </div>
          <div class="right-btn">
            Registered As : <button @click="roleswitch" class="forth-btn">{{ role }}</button>
          </div>
            
         
        </div>
       
        
        <div v-show="role == 'Student'" class="progress" :style="{ width: progress }"></div>



        <div class="form-footer">
          Already have an account? <router-link to="login">Login</router-link>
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
  company_name:'edutech',
  company_website:'edutect.com',
  company_type:'education',
  company_location:'dekhi',
  company_description:'our vision is to provided education to those in need',
  company_hr:'rohan',
  email:'rohan@gmail.com',
  password:'12345',
  company_hr_contact:'9067128923',
  role:'Company'
  

})
const student_register_form = reactive({
  name: 'gurshan',
  gender: 'Male',
  age: '20',
  contact: '2907814567',
  state: 'punjba',
  city: 'mukerian',
  pin: '123456',
  roll_number: '33455',
  experience:'3',
  cgpa: '8.6',
  branch: 'mechinal',
  batch:'2424',
  user_name: 'sharan',
  email: 'sharan@gmail.com',
  password: '123456',
  github_link: 'hello',
  linkdln_link: 'time',
  role:'Student'
});

const nextstep = () => {
  //for step 0 name,gender,dob,contact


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
      alert.status_code=response.data.status_code;
      alert.message=response.data.message;
      if(response.data.status_code == 0 ){
        router.push({name:'login',query:{registered:true,role:'Student'}});
      }
    }else{
      const response = await auth.register(company_register_form);
      console.log(response.data);
      alert.status_code=response.data.status_code;
      alert.message=response.data.message;
      if(response.data.status_code == 0 ){
        router.push({name:'login',query:{registered:true,role:'Company'}});
      }
      
    };
  }catch(error){
    console.log(error);
  }finally{
    isloading.value=false
  }
}

function reset(){
  console.log('action is getting performed')
  alert.status_code=ref(null);
  alert.message=ref(null);
  return;
}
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
  
  /* Pro Tip: Using a softer gradient than pure black/white */
  background: linear-gradient(to bottom, #1e293b 50%, #f1f5f9 50%);
}

.login-card {
  height: 500px;
  width: 850px;
  display: flex;
  /* Splits left and right */
  background-color: white;
  border-radius: 15px;
  overflow: hidden;
  /* The "Good" Box Shadow: soft and realistic */
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.2), 0 10px 10px -5px rgba(0, 0, 0, 0.1);
}




/* RIGHT SIDE - Form */
.card {
  flex: 1;
  /* Takes 50% */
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
  /* Pushes Back to left, others to right */
  align-items: center;

  position: relative;
  /* Necessary for your progress bar position */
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