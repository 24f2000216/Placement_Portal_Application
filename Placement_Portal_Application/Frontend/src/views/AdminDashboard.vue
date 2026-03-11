<template>
  <div class="body">
    <div class="sidebar">
      <sidebar :info="sidebar_info" :current="current" :user_name="user.name" :user_role="user.role" @changemain="changemain" ></sidebar>
    </div>
    <div class="navbar">
      <Navbar :role="user.role" @dosearch="search"></Navbar>
    </div>
    <div  class="basecard">
      <basecard :cards="base_card" :current="current"></basecard>
    </div>
    <div class="chart" v-if="current=='Dashboard'">
          <chart :data="record" :role="role" ></chart>
        </div>
    <div class="container">
      
      <div class="main">
        <div v-if="current != 'Dashboard'">
          <defaultinfo :record="record" :record_for="current" @reject_drive="rejected" @verify_drive="verify" @download="download" @openupper="openupper"  @block="block"></defaultinfo>
        </div>
      </div>
    </div>
    <div v-if="upper"  class="form">
      <Form :info="upper_info" :form="form" :upper="upper"  @verify_company="verify" @removeupper="removeupper"></Form>
    </div>

  </div>

</template>
<script setup>
import Sidebar from '@/components/sidebar.vue'
import Navbar from '@/components/Navbar.vue'
import basecard from '@/components/basecard.vue'
import defaultinfo from '@/components/defaultinfo.vue'
import chart from '@/components/chart.vue'
import Form from '@/components/Form.vue'

import { ref, reactive,watch, computed,onMounted } from 'vue'
import { useRouter } from 'vue-router'
import adminStore from '@/stores/admin_store.js'
import useAuthStore from '@/stores/auth'

const admin=adminStore();
const router=useRouter();
const auth=useAuthStore();
const current = ref('Dashboard');
const upper =ref(null);
const upper_info=ref(null);
const form=ref(true);
const user = auth.user;
const role=user.role;
const get_data = async (tab) => {

  if (tab == 'Student'){
    await admin.student();
  }else if(tab == 'Dashboard'){
    await admin.dashboard()

  } else if(tab == 'Company'){
    await admin.company();
  }else if(tab == 'Drive'){
    await admin.drive();
  }else if(tab == 'Application'){
    await admin.application();
  }
};
watch(current,(tab) => {
  get_data(tab);

});
const record = computed(() =>{
  if(current.value  == 'Student'){
    return admin.students_data;
  
  }else if(current.value == 'Dashboard'){
    return admin.dashboard_data;

  }else if(current.value == 'Company'){
    console.log(admin.companies_data)
    return admin.companies_data;
  }else if(current.value == 'Drive'){
    return admin.drives_data;
  }else{
    return admin.applications_data
  };
});
const base_card = computed(() =>{
  return admin.base_card;
});

const sidebar_info = [
  {
    name: "Dashboard",
    path: 'src/assets/icons/layout-dashboard.svg'
  },
  {
    name: "Student",
    path: 'src/assets/icons/graduation-cap.svg',
    
  },
  {
    name: "Company",
    path: 'src/assets/icons/building-2.svg'
  },
  {
    name: "Drive",
    path: 'src/assets/icons/square-arrow-right-enter.svg'
  }
];

function changemain(data) {
  current.value = data.name;
}
function removeupper(){
  console.log('done');
  upper.value=null;
}
function openupper(data){
  console.log('work fine');
  console.log(data)
  upper_info.value=data.info;
  upper.value=data.tab;
  form.value=false;
  console.log(upper.value,upper_info.value)
}
async function verify(info){
  console.log('verify function')
 
  const response = await admin.verify(info['id'],info['key']);
  console.log('this is the the final resposen i g ot in the verify fucntion',response)
  if (response['status_code'] == 0 && info['key'] == 'Company'){
    info['info']['Verified']=true;
  }else{
    info['info']['Status']='accepted'
  }
}
async function rejected(info){
  const response =await admin.rejected(info['id'],'verify_drive');
  console.log(response);
  if (response['status_code'] == 0){
    info['info']['Status']='rejected'
  }
}




async function search(data){
 console.log(data)
  const response=await admin.search(data['search_key'],data['key'])
  console.log(response)
  if (response.status_code == 0){
    upper.value=data['search_key'];
    upper_info.value=response.data;
    form.value=false;
  }else{
    console.log('upper is going t o run')
    upper.value='search';
    upper_info.value={'message':'Not Found'}
    form.value=false;
  }

}

async function download(key){
  await admin.download(key);
}
async function block(data){
 
  await admin.block(data.id,data.role);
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
z-index: 300;
display: flex;
justify-content: center;
align-items: center;



}
.chart{
  grid-column: 2/4;
  grid-row: 2/4;
  padding:20px;

}
</style>