<template>
  <div v-if="upper == 'Student' && form == false"  class="form-container">

    <div class="form-header">
     <div>
       <h2>Studnet Details</h2>
      <p>Check Students Details</p>
     </div>
     <div>
      <button class="close" @click="$emit('removeupper')">
        <img src="/src/assets/icons/x.svg">
      </button>
     </div>
    </div>

    <form class="styled-form" >
      <div class="form-group">
        <label >ID</label>
        <input 
          type="text" 
          :placeholder='info["id"]'
          readonly
        />
      </div>
      <div class="form-group">
      <label >User Name</label>
        <input 
          type="text" 
          
          :placeholder='info["User Name"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label>Roll Number</label>
        <input 
          type="number" 
      
          :placeholder='info["Roll Number"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Batch</label>
        <input 
          type="number" 
     
          :placeholder='info["Batch"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Branch</label>
        <input 
          type="number" 
       
          :placeholder='info["Branch"]'
          readonly=
        />
      </div>

      <div class="form-group">
        <label>CGPA</label>
        <input 
          type="number" 
         
          :placeholder='info["CGPA"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label>Gender</label>
        <input 
          type="number" 
  
          :placeholder='info["Gender"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >State</label>
        <input 
          type="number" 
        
          :placeholder='info["State"]'
          readonly
        />
      </div>
    </form>
  </div>

<div v-if="upper == 'Company'  && form == false" class="form-container">
    <div class="form-header">
     <div>
       <h2>Company Details :</h2>
      <p>Validate Provided Details </p>
     </div>
     <div>
      <button class="close" @click="$emit('removeupper')">
        <img src="/src/assets/icons/x.svg">
      </button>
     </div>
    </div>

    <form class="styled-form" >
      <div class="form-group">
        <label >ID</label>
        <input 
          type="text" 
     
          :placeholder='info["id"]'
          readonly
        />
      </div>
      <div class="form-group">
      <label >Company Name</label>
        <input 
          type="text" 
       
          :placeholder='info["Company Name"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Company Type</label>
        <input 
          type="number" 
      
          :placeholder='info["Type"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Company Location</label>
        <input 
          type="number" 
        
          :placeholder='info["Location"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >HR Name</label>
        <input 
          type="number" 
     
          :placeholder='info["HR Name"]'
          readonly=
        />
      </div>

      <div class="form-group">
        <label >HR Email</label>
        <input 
          type="number" 
      
          :placeholder='info["HR Email"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >HR Contact</label>
        <input 
          type="number" 
      
          :placeholder='info["HR Contact"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label v-if="info['Verified'] == false" for="cgpa">
          The Company is Not Verified Yet
        </label>
        <label v-else >
          The Company is Verified 
        </label>

       
        
      </div>

     
      <div v-if="info['Verified'] == false" class="form-actions">
       
        <button type="button" @click="$emit('verify_company',{'info':info,'id':info['id'],key:'Company'})" class="btn-primary">Verify</button>
      </div>
    </form>
  </div>


<div v-if="upper == 'Drive'  && form == false" class="form-container">
    <div class="form-header">
     <div>
       <h2>Placement Drive Details :</h2>
      <p>Validate Provided Details </p>
     </div>
     <div>
      <button class="close" @click="$emit('removeupper')">
        <img src="/src/assets/icons/x.svg">
      </button>
     </div>
    </div>

    <form class="styled-form" >
      <div class="form-group">
        <label >Title</label>
        <input 
          type="text" 
        
          :placeholder='info["Title"]'
          readonly
        />
      </div>
      <div class="form-group">
      <label >Job Type</label>
        <input 
          type="text" 
     
          :placeholder='info["Job Type"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Location</label>
        <input 
          type="number" 
         
          :placeholder='info["Location"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Eligibility CCGPA</label>
        <input 
          type="number" 
         
          :placeholder='info["Eligibility CGPA"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Skill Required</label>
        <input 
          type="number" 
        
          :placeholder='info["Skill Required"]'
          readonly=
        />
      </div>

      <div class="form-group">
        <label >Salary</label>
        <input 
          type="number" 
       
          :placeholder='info["Salary"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Created Data</label>
        <input 
          type="number" 
       
          :placeholder='info["Created Date"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Deadline</label>
        <input 
          type="number" 
        
          :placeholder='info["Deadline"]'
          readonly
        />
      </div>
      <div class="form-group">
        <label >Total Application</label>
        <input 
          type="number" 
       
          :placeholder='info["Total Application"]'
          readonly
        />
      </div>

  
    </form>
  </div>



  <div v-if="upper == 'Application'  && form == false" class="form-container">
    <div class="form-header">
     <div>
       <h2>Application Details :</h2>
      <p>Validate Provided Details </p>
     </div>
     <div>
      <button class="close" @click="$emit('removeupper')">
        <img src="/src/assets/icons/x.svg">
      </button>
     </div>
    </div>

    <form class="styled-form" >
      <div class="form-group">
        <label >Student Name</label>
        <input 
          type="text" 
         
          :placeholder='info["Student Name"]'
          readonly
        />
      </div>
      <div class="form-group">
      <label >Student Rollnumber</label>
        <input 
          type="text" 
       
          :placeholder='info["Roll Number"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Student Experience</label>
        <input 
          type="number" 
         
          :placeholder='info["Experience"]'
          readonly
        />
      </div>
       <div class="form-group">
        <label >Student Contact</label>
        <input 
          type="number" 
      
          :placeholder='info["Contact"]'
          readonly
        />
      </div>
       <div class="form-group">
        <label >Student CGPA</label>
        <input 
          type="number" 
      
          :placeholder='info["CGPA"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Eligibility CCGPA</label>
        <input 
          type="number" 
      
          :placeholder='info["Eligibility CGPA"]'
          readonly
        />
      </div>
       <div class="form-group">
        <label >Job Type</label>
        <input 
          type="text" 
        
          :placeholder='info["Job Type"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label >Skill Required</label>
        <input 
          type="text" 
        
          :placeholder='info["Skill Required"]'
          readonly=
        />
      </div>

      <div class="form-group">
        <label >Salary</label>
        <input 
          type="number" 
        
          :placeholder='info["Salary"]'
          readonly
        />
      </div>



      <div class="form-group">
        <label >Deadline</label>
        <input 
          type="text" 
      
          :placeholder='info["Deadline"]'
          readonly
        />
      </div>
     
    

  
    </form>
  </div>




<div v-if="upper == 'search'  && form == false" class="form-container">
    <div class="form-header">
     <div>
       <h2>Not Found:</h2>
      <p>Please Check Entered Detail's </p>
     </div>
     <div>
      <button class="close" @click="$emit('removeupper')">
        <img src="/src/assets/icons/x.svg">
      </button>
     </div>
    </div>

  </div>

<div v-if="upper == 'Drive'  && form == true" class="form-container">
    <div class="form-header">
     <div>
       <h2>Create Drive :</h2>
      <p>Fill in Details For The Drive </p>
     </div>
     <div>
      <button class="close" @click="$emit('removeupper')">
        <img src="/src/assets/icons/x.svg">
      </button>
     </div>
    </div>

    <form class="styled-form" >
      <div class="form-group">
        <label for="studentName">Tittle</label>
        <input 
          v-model="drive_data.Tittle"
          type="text" 
         
         
        />
      </div>
      <div class="form-group">
      <label for="studentName">Description</label>
        <input 
        v-model="drive_data.Description"
          type="text" 
         
        />
      </div>

      <div class="form-group">
        <label for="cgpa">Salary</label>
        <input 
        v-model="drive_data.Salary"
          type="number" 
         
        />
      </div>

      <div class="form-group">
        <label for="cgpa">Location</label>
        <input 
        v-model="drive_data.Location"
          type="text" 
          
        />
      </div>

      <div class="form-group">
        <label for="cgpa">Job Type</label>
        <input 
        v-model="drive_data.Job_Type"
          type="text" 
         
        />
      </div>

      <div class="form-group">
        <label for="cgpa">Eligibity CGPA</label>
        <input 
        v-model="drive_data.Eligibility_CGPA"
          type="number" 
        
        />
      </div>

      <div class="form-group">
        <label for="cgpa">Skill Required</label>
        <input 
        v-model="drive_data.Skill_Required"
          type="text" 
         
        />
      </div>
      <div class="form-group">
        <label for="cgpa">Deadline</label>
        <input 
        v-model="drive_data.Deadline"
          type="date"
        
        />
      </div>

 
     
      <div class="form-actions">
       
        <button type="button" @click="create_drive()" class="btn-primary">Create</button>

      </div>
    </form>
  </div>


  <div v-if="upper == 'company_profile'  && form == false" class="form-container">
    <div class="form-header">
     <div>
       <h2>Company Details :</h2>
      <p>Check Provided Details </p>
     </div>
     <div>
      <button class="close" @click="$emit('removeupper')">
        <img src="/src/assets/icons/x.svg">
      </button>
     </div>
    </div>

    <form class="styled-form" >
      <div class="form-group">
        <label for="studentName">Company Name</label>
        <input 
          type="text" 
         
          :placeholder='info["Company Name"]'
          readonly
        />
      </div>
      <div class="form-group">
      <label for="studentName">Company Type</label>
        <input 
          type="text" 
       
          :placeholder='info["Type"]'
          readonly
        />
      </div>

       <div class="form-group">
        <label for="cgpa">Company Location</label>
        <input 
          type="text" 
      
          :placeholder='info["Location"]'
          readonly
        />
      </div>
       <div class="form-group">
        <label for="cgpa">HR Name</label>
        <input 
          type="text" 
      
          :placeholder='info["HR Name"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label for="cgpa">HR Email</label>
        <input 
          type="text" 
      
          :placeholder='info["HR Email"]'
          readonly
        />
      </div>
       <div class="form-group">
        <label for="cgpa">HR Contact</label>
        <input 
          type="text" 
        
          :placeholder='info["HR Contact"]'
          readonly
        />
      </div>
    </form>
  </div>


  <div v-if="upper == 'student_profile'  && form == false" class="form-container">
    <div class="form-header">
     <div>
       <h2>Student Details :</h2>
      <p>Check Provided Details </p>
     </div>
     <div>
      <button class="close" @click="$emit('removeupper')">
        <img src="/src/assets/icons/x.svg">
      </button>
     </div>
    </div>

    <form class="styled-form" >
      <div class="form-group">
        <label for="studentName">Student Name</label>
        <input 
          type="text" 
         
          :placeholder='info["User Name"]'
          readonly
        />
      </div>
      <div class="form-group">
      <label for="studentName">Studnet Email</label>
        <input 
          type="text" 
       
          :placeholder='info["Email"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label for="cgpa">Student Rollnumber</label>
        <input 
          type="number" 
         
          :placeholder='info["Roll Number"]'
          readonly
        />
      </div>
       <div class="form-group">
        <label for="cgpa">Branch</label>
        <input 
          type="text" 
      
          :placeholder='info["Branch"]'
          readonly
        />
      </div>
       <div class="form-group">
        <label for="cgpa">Batch</label>
        <input 
          type="text" 
      
          :placeholder='info["Batch"]'
          readonly
        />
      </div>

      <div class="form-group">
        <label for="cgpa">Contact</label>
        <input 
          type="number" 
      
          :placeholder='info["Contact"]'
          readonly
        />
      </div>
       
    </form>
  </div>


</template>
<script setup>
import { defineProps,defineEmits ,ref,reactive} from 'vue';
import companystore from '@/stores/company_store';
import useAuthStore from '@/stores/auth';
const auth=useAuthStore();
const company=companystore();
const drive_data=reactive({
 Tittle:'',
 Description:'',
 Salary:'',
 Location:'',
 Job_Type:'',
 Eligibility_CGPA:'',
 Skill_Required:'',
 Deadline:'',
 company_id:auth.user.id,

})

const prop = defineProps({
  info:{
    required:true,
  },
  upper:{
    type:String,
    required:true
  },
  form:{
    required:true
  }
})
const emit =defineEmits(['verify_company','removeupper','create_drive']);

async function create_drive(){
  const response = await company.make_drive(drive_data);
  console.log('tis is the form',response)
  if (response['status_code'] == 0){
    const response =await company.placement(auth.user.id);
    emit('removeupper');
    
  }
}



</script>
<style >
.form-container {
  background: #ffffff;
  position: absolute;
  border-radius: 16px;
  border: 1px solid #edf2f7;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05);
  max-height:90.6%;
  width:70.6%;
  overflow-y: scroll;
  scrollbar-width: none;
  min-height: 30%;
  padding-bottom: 100px;
  
  
}

.form-header {
  padding: 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  position: sticky;
  top: 0px;
  background-color: white;
  padding-bottom: 10px;
  
  
}

.form-header h2 {
  font-size: 1.25rem;
  font-weight: 700;
  color: #1e293b;
  margin: 0;
}

.form-header p {
  font-size: 0.875rem;
  color: #64748b;
  margin-top: 4px;
}


.form-group {
  margin: 20px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

label {
  font-size: 0.85rem;
  font-weight: 600;
  color: #475569;
}


input, select {
  padding: 12px 16px;
  border-radius: 8px;
  border: 1px solid #e2e8f0;
  font-size: 0.95rem;
  color: #1e293b;
  transition: all 0.2s ease;
  outline: none;
}


input:focus, select:focus {
  border-color: #4f46e5;
  box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.1);
}


.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 24px;
}

.btn-primary {
  background-color: #4f46e5;
  color: white;
  padding: 10px 20px;
  margin:10px;
  border-radius: 8px;
  border: none;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
}

.btn-primary:hover {
  background-color: #4338ca;
}

.btn-secondary {
  background-color: #f8fafc;
  color: #64748b;
  padding: 10px 20px;
  border-radius: 8px;
  border: 1px solid #e2e8f0;
  font-weight: 600;
  cursor: pointer;
}

.btn-secondary:hover {
  background-color: #f1f5f9;
}
.close{
 
  height:1.7rem;
  width:2rem;
  background-color: transparent;
  border:none;
  cursor: pointer;
}
img{
   height:1.7rem;
  width:2rem;
}

</style>