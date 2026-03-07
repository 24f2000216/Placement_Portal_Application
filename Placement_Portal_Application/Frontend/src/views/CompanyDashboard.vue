<template>
  <div class="body">
    <div class="sidebar">
      <sidebar :info="sidebar_info" :current="current" @changemain="changemain" ></sidebar>
    </div>
    <div class="navbar">
      <Navbar @dosearch="search"></Navbar>
    </div>
    <div  class="basecard">
      <basecard :cards="base_card" :current="current"></basecard>
    </div>
    <div class="container">
      <div class="main">

        <companydefaultinfo :record="record || []"  :record_for="current" @create_drive="create_drive" @download="download" @openupper="openupper"  ></companydefaultinfo>
      </div>
    </div>
    <div v-if="upper"  class="form">
      <Form :info="upper_info" :form="form" :upper="upper" @removeupper="removeupper"></Form>
    </div>

  </div>

</template>

<script setup>
import Sidebar from '@/components/sidebar.vue'
import Navbar from '@/components/Navbar.vue'
import basecard from '@/components/basecard.vue'
import companydefaultinfo from '@/components/company_defaultinfo.vue'
import Form from '@/components/Form.vue'
import useAuthStore from '@/stores/auth'
import compnaystore from '@/stores/company_store'
import {ref,watch,computed,onMounted} from 'vue'
const auth=useAuthStore();
const form=ref(false);
const company=compnaystore;
const show= computed(() => {
  return company.base_card && 
        base_card !== 'undefined' && 
        Object.keys(base_card.value).length > 0;
});
const sidebar_info = [
  {
    name: "Dashboard",
    path: 'src/assets/icons/layout-dashboard.svg'
  },
  {
    name: "Placement Drive",
    path: 'src/assets/icons/graduation-cap.svg'
  },
  {
    name: "Application",
    path: 'src/assets/icons/building-2.svg'
  }
 
];

const current = ref('Drive');
const upper =ref(null);
const upper_info=ref(null);
const get_data = async (tab) => {

  if (tab == 'Dashboard'){
    await company.dashboard();
  }else if(tab == 'Placement'){
    await company.placement();
  }else{
    await company.application;
}}

watch(current,(tab) => {
  get_data(tab);

});
const record = computed(() =>{
  if(current.value  == 'Dashboard'){
    return company.dashboard;
  
  }else if(current.value == 'Placement'){
    return company.drive_data;
  }else if(current.value == 'Application'){
    return company.application_data;
  }
});
const base_card = computed(() =>{
  return company.base_card;
});
function changemain(data) {
  current.value = data.name;
}
function removeupper(){
  
  upper.value=null;
}
function create_drive(){
    form.value=true;
    upper.value='Drive';

}
function openupper(data){
  upper_info.value=data.info;
  upper.value=data.tab;

}
async function search(data){
  
  const response=await company.search(data['role'],data['key'])
  if (response.status_code == 0){
    upper.value=data['role'];
    upper_info.value=response.data;
  }else{
    upper.value='search';
    upper_info.value={'message':'Not Found'}
  }

}

async function download(key){
  await company.download(key);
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
</style>