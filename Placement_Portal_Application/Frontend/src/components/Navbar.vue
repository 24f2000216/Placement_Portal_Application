<template>
  <header class="navbar-container">
    <div class="nav-left">
      <h1 class="page-title">Welcome</h1>
      <span class="box-1">Thanks For Connecting With us</span>
    </div>

    

    <div class="nav-right">
      <div class="nav-center">
      <div class="search">
        <select v-if="role == 'Admin'" v-model="search_key" class="select">
          <option value="Student">Student</option>
          <option vlaue="Company">Company</option>
          <option value="Drive">Drive</option>
          <option value="Application">Application</option>
        </select>

        <select v-if="role == 'Company'" v-model="search_key" class="select">
          <option value="Drive">Drive</option>
          <option value="Application">Application</option>
        </select>

        <select v-if="role == 'Studnet'" v-model="search_key" class="select">
          <option value="Drive">Drive</option>
          <option value="Application">Application</option>
        </select>
        
        <input v-model="search" type="text" placeholder="Search for drives, companies..." class="search-input">
        <button @click="searching" class="btn">
          <img src="/src/assets/icons/search.svg">
        </button>
      </div>
    </div>
     

     
      
    </div>
  </header>
</template>
<script setup>
import {ref,defineEmits,defineProps} from 'vue'
const search_key=ref('');
const search=ref('');
const props=defineProps({
  role:{
    type:String,
    required:true,
  }
})
const emit = defineEmits(['dosearch']);


function searching(){
  if(search){
    emit('dosearch',{'search_key':search_key.value,"key":search.value})
  };
}
</script>
<style scoped>
.navbar-container {
  height: 80px;
  width:100%;
  background-color: #ffffff;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 15px;
  border-bottom: 1px solid #f1f5f9;
  position:sticky;
  top:0px;
  margin-bottom: 10px;;
}

/* Left Section */
.page-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1e293b;
  margin: 0;
}

.box-1 {
  font-size: 0.85rem;
  color: #94a3b8;
  display: block;
}


.nav-center {
  flex: 1;
  max-width: 400px;
  margin: 0 40px;
}

.search {
  position: relative;
  display: flex;
  align-items: center;
  outline: black;
  justify-content: space-between;

}

input{
  border: none;
}
.btn{
  cursor: pointer;
  background-color: transparent;
  border: none;
}
.select{
  background-color: white;
  cursor: pointer;
  outline: none;
  padding:8px;
  color: grey;
  margin-left: 5px;
}
.search-input {
  width: 100%;
  padding: 12px 16px 12px 16px;
  
  border-radius: 12px;
  font-size: 0.9rem;
  transition: all 0.2s ease;
  background-color: transparent;
}

.search-input:focus {
  outline: none;
  border-color: #4f46e5;
  background-color: #ffffff;
  box-shadow: 0 0 0 4px rgba(79, 70, 229, 0.05);
}


.nav-right {
  display: flex;
  align-items: center;
  gap: 20px;
}

.icon-btn {
  background: none;
  border: none;
  color: #64748b;
  cursor: pointer;
  position: relative;
  padding: 8px;
  border-radius: 10px;
  transition: background 0.2s;
}

.icon-btn:hover {
  background-color: #f1f5f9;
  color: #4f46e5;
}



</style>