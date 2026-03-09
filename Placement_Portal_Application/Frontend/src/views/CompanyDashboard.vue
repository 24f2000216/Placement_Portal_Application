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
    <div class="container">
      <div class="main">

        <companydefaultinfo :record="record || []"  :record_for="current" @updatestatus="updatestatus" @create_drive="create_drive" @download="download" @openupper="openupper"  ></companydefaultinfo>
      </div>
    </div>
    <div v-if="upper != null"  class="form">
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
const company=compnaystore();
const user=auth.user;
const show= computed(() => {
  return company.base_card && 
        base_card !== 'undefined' && 
        Object.keys(base_card.value).length > 0;
});
const sidebar_info = [
  {
    name: "Dashboard",
    path: 'src/assets/icons/layout-dashboard.svg',
    key:'Dashboard'
  },
  {
    name: "Placement Drive",
    path: 'src/assets/icons/graduation-cap.svg',
    key:'Drive'
  },
  {
    name: "Application",
    path: 'src/assets/icons/building-2.svg',
    key:'Application'
  }
 
];

const current = ref('Drive');
const upper =ref(null);
const upper_info=ref(null);
const get_data = async (tab) => {
  console.log('in get data methods',tab);
  if (tab == 'Dashboard'){
    await company.dashboard();
  }else if(tab == 'Drive'){
    console.log('got in drive')
    await company.placement(user.id);
  }else{
    await company.application(user.id);
}}

watch(current,(tab) => {
  get_data(tab);

});
const record = computed(() =>{
  if(current.value  == 'Dashboard'){
    return company.dashboard;
  
  }else if(current.value == 'Drive'){
    return company.drive_data;
  }else if(current.value == 'Application'){
    return company.application_data;
  }
});

const base_card = computed(() =>{
  return company.base_card;
});
function changemain(data) {
  current.value = data.key;
}
function removeupper(){
  console.log('remove upper is working')
  upper.value=null;
  form.value=false;
}
function create_drive(){
    form.value=true;
    upper.value='Drive';

}
async function updatestatus(info){
  await company.update_status(info['id'],info['key'],intfo['student_id']);
}

function openupper(data){
  upper_info.value=data.info;
  upper.value=data.tab;

}
async function search(data){
  const response=await company.search(user,data['search_key'],data['key'])
  if (response.status_code == 0){
    console.log('in the start point')
    console.log(response);
    form.value=false;
    upper.value=data['search_key'];
    upper_info.value=response.data;
    console.log(form.value,upper.value,upper_info.value)
  
  }else{
    upper.value='search';
    upper_info.value={'message':'Not Found'}
  }

}

async function download(key){
  await company.download(auth.user.id,key);
}
onMounted( async () =>{
  try{
    console.log('got the mount')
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