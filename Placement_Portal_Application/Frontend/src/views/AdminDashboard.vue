<template>
  <div class="body">
    <div class="sidebar">
      <sidebar :info="sidebar_info" :current="current" @changemain="changemain" ></sidebar>
    </div>
    <div class="navbar">
      <Navbar @dosearch="search"></Navbar>
    </div>
    <div class="basecard">
      <basecard :cards="base_card" :current="current"></basecard>
    </div>
    <div class="container">
      <div class="main">

        <defaultinfo :record="record" :record_for="current" @download="download" @openupper="openupper"  @block="block"></defaultinfo>
      </div>
    </div>
    <div v-if="upper"  class="form">
      <Form :info="upper_info" :form="form" :upper="upper" @verify_company="verify_company" @removeupper="removeupper"></Form>
    </div>

  </div>

</template>
<script setup>
import Sidebar from '@/components/sidebar.vue'
import Navbar from '@/components/Navbar.vue'
import basecard from '@/components/basecard.vue'
import defaultinfo from '@/components/defaultinfo.vue'
import Form from '@/components/Form.vue'

import { ref, reactive,watch, computed,onMounted } from 'vue'
import { useRouter } from 'vue-router'
import adminStore from '@/stores/admin_store.js'
import useAuthStore from '@/stores/auth'
import { formToJSON } from 'axios'
const admin=adminStore();
const router=useRouter();
const auth=useAuthStore();
const current = ref('Student');
const upper =ref(null);
const upper_info=ref(null);
const form=ref(true);
const get_data = async (tab) => {

  if (tab == 'Student'){
    await admin.student();
  }else if(tab == 'Company'){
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
  
  }else if(current.value == 'Company'){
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
    path: 'src/assets/icons/graduation-cap.svg'
  },
  {
    name: "Company",
    path: 'src/assets/icons/building-2.svg'
  },
  {
    name: "Placement Drive",
    path: 'src/assets/icons/square-arrow-right-enter.svg'
  },
  {
    name: "Application",
    path: 'src/assets/icons/file-user.svg'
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
async function verify_company(info){
  
  await admin.verify(info['id']);
  info['Verified']=true;


}
async function search(data){
  console.log('this is data',data['role'],data['key']);
  const response=await admin.search(data['role'],data['key'])
  console.log(response);
  if (response.status_code == 0){
    upper.value=data['role'];
    upper_info.value=response.data;
  }else{
    console.log('not searc h shoule go here')
    upper.value='search';
    upper_info.value={'message':'Not Found'}
  }

}
async function download(key){
  await admin.download(key);
}
async function block(data){
  console.log(data)
  await admin.block(data.id,data.role);
}
onMounted( async () =>{
  try{
    const response=await get_data(current.value);
  console.log('thisis the reposen i am gettign')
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
</style>