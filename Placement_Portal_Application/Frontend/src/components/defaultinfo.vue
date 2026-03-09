<template>
   <main v-if="record_for == 'Student'  && !record.length">
   <span class="section-title">Student Record</span><hr>
   <span class="section-subtitle">No Student Registered Till now</span>

  </main>
  <main v-if="record_for == 'Student' && record.length" class="main-viewport">
    <div class="table-controls">
      <div class="control-left">
        <h2 class="section-title">Student Records</h2>
        <p class="section-subtitle">Manage student eligibility and portal access</p>
      </div>
      <div class="control-right">
        <button @click="download_data()" class="btn-download">
           <img src="/src/assets/icons/download.svg">
          Export CSV
        </button>
      </div>
    </div>

    <div class="table-container">
      <table class="student-table">
        <thead>
          <tr>
            <th v-for="key in table_keys">{{ key }}</th>


          </tr>
        </thead>
        <tbody>
          <tr v-for="student in record">
            <td v-for="key_ in table_keys">
              <div class="user-cell">
                <span @click="$emit('openupper',{'info':student,'tab':record_for})" v-if="key_ == 'User Name'">
                 <button class="pointer"> {{ student['User Name'] }}</button>
                </span>
                <span v-else>
                  
                <span v-if="key_ != 'Action'">{{ student[key_] }}</span>
                <span v-if="key_ == 'Action'">

                  <button v-if="student[key_] == false" class="block btn"
                    @click="$emit('block', { id: student['id'], role: record_for })">Block</button>
                  <button v-if="student[key_] == true" class="unblock btn"
                    @click="$emit('block', { id: student['id'], role: record_for })">UnBlock</button>
                </span>
                </span>
              </div>

              
            </td>

          </tr>


        </tbody>
      </table>
    </div>
  </main>



  
  <main v-if="record_for == 'Company'" class="main-viewport">
  

    <div class="table-controls">
      <div class="control-left">
        <h2 class="section-title">Company Records</h2>
        <p class="section-subtitle">Manage Company eligibility and Analyze</p>
      </div>
      <div class="control-right">
        <button @click="download_data()" class="btn-download">
           <img src="/src/assets/icons/download.svg">
          Export CSV
        </button>
      </div>
    </div>

    <div class="table-container">
      <table class="student-table">
        <thead>
          <tr>
            <th v-for="key in table_keys">
              <span v-show="key != 'Verified' && key != 'id'">{{ key }}</span>
            </th>


          </tr>
        </thead>
        <tbody>
          <tr v-for="company in record">
            <td v-for="key_ in table_keys">
              <div class="user-cell">
                
                <span v-show="key_ != 'Verified' && key_ != 'id'">
                  <span @click="$emit('openupper',{'info':company,'tab':record_for})" class="verified pointer" v-if="key_ == 'Company Name' && company['Verified'] == 1">

                    {{ company['Company Name'] }}
                  </span>
                  <span  @click="$emit('openupper',{'info':company,'tab':record_for})" class="unverified pointer" v-if="key_ == 'Company Name' && company['Verified'] == 0">

                    {{ company['Company Name'] }}

                  </span>

                  <span v-if="key_ != 'Action' && key_ != 'Company Name'">{{ company[key_] }}</span>
                  <span v-if="key_ == 'Action'">

                    <button v-if="company[key_] == false" class="block btn"
                      @click="$emit('block', { id: company['id'], role: record_for })">Block</button>
                    <button v-if="company[key_] == true" class="unblock btn"
                      @click="$emit('block', { id: company['id'], role: record_for })">UnBlock</button>
                  </span>
                </span>



              </div>
            </td>

          </tr>


        </tbody>
      </table>
    </div>
  </main>



 

  <main v-for="(company,company_name) in record" v-if="record_for == 'Drive' " class="main-viewport">
  

    <div  class="table-controls">
      <div class="control-left">
        <h2 class="section-title">{{ company_name }} Records</h2>
        <p class="section-subtitle">Manage Company eligibility and Analyze</p>
      </div>
      <div class="control-right">
        <button @click="download_data()" class="btn-download">
           <img src="/src/assets/icons/download.svg">
          Export CSV
        </button>
      </div>
    </div>
    <div  class="table-container">
      <table    class="student-table">
        <thead>
          <tr>
            <th >Title</th>
            <th>Job Type</th>
            <th>Location</th>
            <th>Salary</th>
            <th>Skill Required</th>
            <th>CGPA Required</th>
            <th>Deadline</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody>
          <tr  v-for="drive in company ">
            <td>
              <div class="user-cell" >
                <span >
                  <button v-if="drive['Status']=='accepted'" class="btn adot" @click="emit('openupper',{'info':drive,'tab':'Drive'})">{{ drive['Title'] }}</button>
                  <button v-if="drive['Status']=='rejected'" class="btn rdot" @click="emit('openupper',{'info':drive,'tab':'Drive'})">{{ drive['Title'] }}</button>
                  <button v-if="drive['Status']=='pending'" class="btn pdot" @click="emit('openupper',{'info':drive,'tab':'Drive'})">{{ drive['Title'] }}</button>
                </span>
              </div>
            </td>
           
            <td>
              <div class="user-cell" >
                {{ drive['Job Type'] }}
              </div>
            </td>
            <td>
              <div class="user-cell" >
                {{ drive['Location'] }}
              </div>
            </td>
            <td>
              <div class="user-cell" >
                {{ drive['Salary'] }}
              </div>
            </td>
            <td>
              <div class="user-cell" >
                {{ drive['Skill Required'] }}
              </div>
            </td>
            <td>
              <div class="user-cell" >
                {{ drive['Eligibility CGPA'] }}
              </div>
            </td>
            <td>
              <div class="user-cell" >
                {{ drive['Deadline'] }}
              </div>
            </td>
            <td>
              <div class="user-cell" >
               <span v-if="drive['Status'] == 'pending'">
                <button class="btn verify" @click="emit('verify_drive',{'info':drive,'id':drive['id'],key:'verify_drive'})">Verify</button>
                <button class="btn reject" @click="emit('reject_drive',{'info':drive,'id':drive['id'],key:'Rejected'})">Reject</button></span>
              <span v-else>
                <button class="btn view" @click="emit('openupper',{'info':drive,'tab':'Drive'})">View</button>

              </span>
                

                
               
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </main>


  
</template>
<script setup>
import { defineProps,defineEmits, computed } from 'vue';
const props = defineProps({
  record: {
  
    required: true,
  },
  record_for: {
    type: String,
    required: true
  }

});
const emit= defineEmits(['block','openupper','download','verify_drive','reject_drive']);
function download_data(){
  emit('download',props.record_for)
}
const table_keys = computed(() => {
  if (props.record && props.record.length > 0) {
    return Object.keys(props.record[0]);
  }
  return [];
})


</script>
<style>
.main-viewport {
  padding: 0;
  /* Let the container handle outer padding */
  padding-left: 15px;
}

/* Header Controls */
.table-controls {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 24px;

}

.section-title {
  font-size: 1.4rem;
  font-weight: 700;
  color: #1e293b;
  margin: 0;
}

.section-subtitle {
  font-size: 0.9rem;
  color: #64748b;
  margin-top: 4px;
}

/* Download Button Styling */
.btn-download {
  display: flex;
  align-items: center;
  gap: 8px;
  background-color: #ffffff;
  border: 1px solid #e2e8f0;
  padding: 10px 18px;
  border-radius: 10px;
  font-weight: 600;
  color: #475569;
  cursor: pointer;
  transition: all 0.2s;
}

.btn-download:hover {
  background-color: #f8fafc;
  border-color: #cbd5e1;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

/* Table Design */
.table-controls {
  position: sticky;
  top: 0;
  background-color: white;
  padding-bottom: 15px;
  z-index:200;
}

.table-container {
  background: white;
  border-radius: 16px;
  border: 1px solid #edf2f7;
  overflow: hidden;
  /* Clips the corners of the table to match container radius */
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.02);
  width:100%;
}

.student-table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;



}

.student-table th {
  background-color: #f8fafc;
  padding: 16px 24px;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #64748b;
  font-weight: 700;
  border-bottom: 1px solid #edf2f7;
}

.student-table td {
  padding: 18px 24px;
  font-size: 0.9rem;
  color: #334155;
  border-bottom: 1px solid #f1f5f9;
}



/* Visual Components inside Table */
.user-cell {
  display: flex;
  align-items: center;
  gap: 12px;
  font-weight: 500;
}

.avatar {
  width: 32px;
  height: 32px;
  background: #e2e8f0;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.75rem;
  font-weight: 700;
  color: #475569;
}

.cgpa-badge {
  background: #f1f5f9;
  padding: 4px 8px;
  border-radius: 6px;
  font-family: 'Courier New', Courier, monospace;
  /* Monospace for alignment */
  font-weight: 600;
}

/* Status Badges */
.badge {
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: 600;
}

.status-active {
  background: #dcfce7;
  color: #166534;
}

.status-blocked {
  background: #fee2e2;
  color: #991b1b;
}

/* Action Buttons */
.btn-block {
  background: none;
  border: 1px solid #fee2e2;
  color: #ef4444;
  padding: 6px 14px;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
}

.btn-block:hover {
  background: #fef2f2;
}

/* Utility Classes */
.text-right {
  text-align: right;
}

.text-mono {
  font-family: monospace;
  color: #64748b;
}

.block {
  background-color: #fee2e2;
  /* Light red */
  color: #dc2626;
  /* Dark red text */
  border: 1px solid #fecaca;

}

.btn {
  height: 2rem;
  width: 4rem;
  border-radius: 20%;
  cursor: pointer;
  border: none;
  background: transparent;
}

.block:hover {
  background-color: #dc2626;
  /* Turn solid red */
  color: white;
  box-shadow: 0 4px 12px rgba(220, 38, 38, 0.2);
  transform: translateY(-2px);
  /* Slight lift effect */

}

.unblock {
  background-color: #f0fdf4;
  /* Light green */
  color: #16a34a;
  /* Dark green text */
  border: 1px solid #bbf7d0;
}

.unblock:hover {
  background-color: #16a34a;
  /* Turn solid green */
  color: white;
  box-shadow: 0 4px 12px rgba(22, 163, 74, 0.2);
  transform: translateY(-2px);
}
.verified{
  position: relative;

}
.verified::before{
  content:'';
  position: absolute;
  top:-15px;
  left:-10px;
  height:0.5rem;
  width:0.5rem;
  background-color:yellowgreen;
  border-radius: 50%;
  
}

.unverified{
  position: relative;

}
.unverified::before{
  content:'';
  position: absolute;
  top:-15px;
  left:-10px;
  height:0.5rem;
  width:0.5rem;
  background-color: red;
  border-radius: 50%;
  
}
.pointer{
  background-color: transparent;
  border: none;
  cursor: pointer;

}
.verify{
  border: none;
  transition: background-color 0.9s ease-out;
  transition: transform 0.9s ease-out;
}
.view{
  border:none;
  transition: background-color 0.9s ease-out;
  transition: transform 0.9s ease-out;
}
.view:hover{
  background-color: rgb(101, 101, 224);
  color: white;

}
.verify:hover{
  background-color: rgb(101, 101, 224);
  color: white;

}
.reject:hover{
  background-color: rgb(215, 119, 119);
  color: white;
}
.pdot::before{
  content:'';
  position: absolute;
  height:0.5rem;
  width:0.5rem;
  top:-15px;
  left:0;
  background-color: rgba(70, 70, 233, 0.509);
  border-radius: 50%;


}
.adot::before{
  content:'';
  position: absolute;
  height:0.5rem;
  width:0.5rem;
  top:-15px;
  left:0;
  background-color: rgb(178, 239, 86);
  border-radius: 50%;


}
.rdot{
  position: relative;
}
.adot{
  position:relative
}
.pdot{
  position: relative;
}
.rdot::before{
  content:'';
  position: absolute;
  height:0.5rem;
  width:0.5rem;
  top:-15px;
  left:0;
  background-color: rgb(237, 144, 144);
  border-radius: 50%;


}

</style>