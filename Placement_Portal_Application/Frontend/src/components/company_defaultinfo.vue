<template>
  
  <main v-show="record_for == 'Drive'" class="main">
    <div class="table-head">
      <div class="control-left">
        <h2 class="title">Student Records</h2>
        <p class="subtitle">Manage student eligibility and portal access</p>
      </div>
      <div class="control-right">
        <button @click="$emit('create_drive')" class=" btn btn-download">
           <img src="/src/assets/icons/layers-plus.svg">
          Create Drive
        </button>
        <button @click="download_data()" class=" btn btn-download">
           <img src="/src/assets/icons/download.svg">
          Export CSV
        </button>
      </div>
    </div>

    <div class="table-body">
      <table class="table">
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


  <main v-show="record_for == 'Application'" class="main">
    <div class="table-head">
      <div class="control-left">
        <h2 class="title">Company Records</h2>
        <p class="subtitle">Manage Company eligibility and Analyze</p>
      </div>
      <div class="control-right">
        <button @click="download_data()" class="btn-download">
           <img src="/src/assets/icons/download.svg">
          Export CSV
        </button>
      </div>
    </div>

    <div class="table-body">
      <table class="table">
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
</template>
<script setup>
import { defineProps,defineEmits, computed } from 'vue';
const props = defineProps({
  record: {
    type: Array,
    required: true,
  },
  record_for: {
    type: String,
    required: true
  }

});
const emit= defineEmits(['create_drive','openupper','download']);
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
.main {
  padding: 0;
  padding-left: 15px;
}


.table-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 24px;

}

.title {
  font-size: 1.4rem;
  font-weight: 700;
  color: #1e293b;
  margin: 0;
}

.subtitle {
  font-size: 0.9rem;
  color: #64748b;
  margin-top: 4px;
}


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


.table-head {
  position: sticky;
  top: 0;
  background-color: white;
  padding-bottom: 15px;
  z-index:200;
}

.table-body{
  background: white;
  border-radius: 16px;
  border: 1px solid #edf2f7;
  overflow: hidden;
  /* Clips the corners of the table to match container radius */
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.02);
}

.table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;



}

.table th {
  background-color: #f8fafc;
  padding: 16px 24px;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #64748b;
  font-weight: 700;
  border-bottom: 1px solid #edf2f7;
}

.table td {
  padding: 18px 24px;
  font-size: 0.9rem;
  color: #334155;
  border-bottom: 1px solid #f1f5f9;
}



.user-cell {
  display: flex;
  align-items: center;
  gap: 12px;
  font-weight: 500;
}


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

.block {
  background-color: #fee2e2;
  color: #dc2626;
  border: 1px solid #fecaca;

}

.btn {
  height: 2rem;
  width: 9rem;
  margin-left: 5px;
  padding: 5px;
  border-radius: 15%;
  cursor: pointer;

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
.control-right{
  display: flex;
  align-items: center;

  
}

</style>