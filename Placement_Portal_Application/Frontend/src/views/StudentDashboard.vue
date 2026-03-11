<template>
  <div class="body">
    <div class="sidebar">
      <sidebar :info="sidebar_info" :current="current" :user_name="user.name" :user_role="user.role" @profile="profile" @changemain="changemain" ></sidebar>
    </div>
    <div class="navbar">
      <Navbar :role="user.role" @dosearch="search"></Navbar>
    </div>
    <div class="main">
         <div  class="basecard">
      <basecard :cards="base_card" :current="current"></basecard>
    </div>
      <div v-if="current == 'Dashboard'">
        <chart :data="record" :role="role"></chart>
      </div>
   
     <div class="container">
    
      <div class="main">
        <div v-if="current != 'Dashboard'">
      
        <student_defaultinfo :record="record || []"  :record_for="current" @apply="apply" @download="download" @openupper="openupper"  ></student_defaultinfo>
      </div>
    </div>
      </div>
     </div>
    <div v-if="upper"  class="form">
      <Form :info="upper_info" :form="form" :upper="upper" @apply="apply" @removeupper="removeupper"></Form>
    </div>
    

  </div>

</template>

<script setup>
import Sidebar from '@/components/sidebar.vue'
import Navbar from '@/components/Navbar.vue'
import basecard from '@/components/basecard.vue'
import student_defaultinfo from '@/components/student_defaultinfo.vue'
import chart from '@/components/chart.vue'
import Form from '@/components/Form.vue'
import useAuthStore from '@/stores/auth'
import studentstore from '@/stores/student_store'
import {ref,watch,computed,onMounted} from 'vue'
const auth=useAuthStore();
const form=ref(false);
const student=studentstore();
const user=auth.user;
const role=user.role;

const sidebar_info = [
  {
    name: "Dashboard",
    path: 'src/assets/icons/layout-dashboard.svg',
    key:'Dashboard'
  },
  {
    name: "Placement Drive",
    path: 'src/assets/icons/graduation-cap.svg',
    key:'drive'
  },
  {
    name: " My Application",
    path: 'src/assets/icons/building-2.svg',
    key:'application'
  }
 
];

const current = ref('Dashboard');
const upper =ref(null);
const upper_info=ref(null);
const get_data = async (tab) => {
 
  if (tab == 'Dashboard'){
    await student.dashboard(user.id);
  }else if(tab == 'drive'){
  
    await student.Drive(user.id);
  }else{
    await student.Application(user.id);
}}

watch(current,(tab) => {
  get_data(tab);

});
const record = computed(() =>{
  if(current.value  == 'Dashboard'){
    return student.dashboard_data;
  
  }else if(current.value == 'drive'){
    return student.placement_data;
  }else if(current.value == 'application'){
    return student.application_data;
  }
});

const base_card = computed(() =>{
  console.log('the problem might be here as the computed propty is going to be all around')
  console.log(student.base_card)
  return student.base_card;
});
async function apply(id){
  
  const response= await student.apply(id,auth.user.id);

}
function changemain(data) {
  console.log('this si hte  dat i am using in the studen tdashbaord')
  console.log(data.key);
  current.value = data.key;
}
function removeupper(){
  upper.value=null;
  form.value=false;
}

function openupper(data){
  upper_info.value=data.info;
  upper.value=data.tab;

}
async function profile(){
  upper_info.value=await student.profile(user.id)
  form.value=false;
  upper.value='student_profile'

}
async function search(data){
  const response=await student.search(user.id,data['key'])
  console.log(response)
  if (response.status_code == 0){
    console.log(data['search'])
    form.value=false;
    upper.value='Application';
    upper_info.value=response.data;
   
  }else{
    upper.value='search';
    upper_info.value={'message':'Not Found'}
  }

}

async function download(key){
  await student.download(auth.user.id,key);
}
onMounted( async () =>{
  try{

    const response=await get_data(current.value);
 
  }catch(error){
    console.log(error)
  }

  
})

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
  display: grid;
  grid-template-columns: 260px 4fr 1fr;
  grid-template-rows: 80px 1fr 3fr;
  grid-template-areas:
    "sidebar navbar navbar"
    "sidebar card calender"
    "sidebar main todo";
  gap: 15px;

}

.sidebar {
  grid-area: sidebar;

}

.navbar {
  grid-area: navbar;

  display: flex;
  align-items: center;
  justify-content: flex-start;
}

.basecard {
  grid-area: card;

}

.container {
  grid-area: main;
  overflow-y: scroll;
  scrollbar-width: none;

}

.main {
  width: 100%;



}
.form{
grid-row: 2/4;
grid-column: 2/4;
z-index: 10000;
display: flex;
justify-content: center;


}
.chart{
  grid-column: 2/4;
  grid-row: 2/4;
  padding:20px;

}
</style>