<template>
  <main v-if="record_for == 'Drive' && !record.length">
    <div class="table-head">
      <div class="control-left">
        <h2 class="title">Placement Drives:</h2>
        <p class="subtitle">Manage And Manintain the Placement Drive Data Here</p>
      </div>
      <div class="control-right">
        <button @click="$emit('create_drive')" class=" btn btn-download">
          <img src="/src/assets/icons/layers-plus.svg">
          Create Drive
        </button>

      </div>
    </div>

  </main>

  <main v-if="record_for == 'Drive' && record.length" class="main">
    <div class="table-head">
      <div class="control-left">
        <h2 class="title">Placement Drives:</h2>
        <p class="subtitle">Manage And Manintain the Placement Drive Data Here</p>
      </div>
      <div class="control-right">
        <button @click="$emit('create_drive')" class="  btn-download">
          <img src="/src/assets/icons/layers-plus.svg">
          Create Drive
        </button>
        <button @click="download_data()" class=" btn-download">
          <img src="/src/assets/icons/download.svg">
          Export CSV
        </button>
      </div>
    </div>

    <div class="table-body">
      <table class="table">
        <thead>
          <tr>
            <th>Title</th>
            <th>Job Type</th>
            <th>Location</th>
            <th>Salary</th>
            <th>Skill Required</th>
            <th>CGPA Required</th>
            <th>Deadline</th>
            <th>Status</th>

          </tr>
        </thead>
        <tbody>
          <tr v-for="drive in record">
            <td>
              <div class="user-cell">

                <span @click="$emit('openupper', { 'info': drive, 'tab': record_for })">
                  <button class="btn"> {{ drive['Title'] }}</button>
                </span>

              </div>
            </td>
            <td>
              <div class="user-cell">
                {{ drive['Job Type'] }}
              </div>
            </td>
            <td>
              <div class="user-cell">
                {{ drive['Location'] }}
              </div>
            </td>
            <td>
              <div class="user-cell">
                {{ drive['Salary'] }}
              </div>
            </td>
            <td>
              <div class="user-cell">
                {{ drive['Skill Required'] }}
              </div>
            </td>
            <td>
              <div class="user-cell">
                {{ drive['Eligibility CGPA'] }}
              </div>
            </td>
            <td>
              <div class="user-cell">
                {{ drive['Deadline'] }}
              </div>
            </td>


            <td>
              <div class="user-cell">
                <span class="status approved" v-if="drive['Status'] == 'accepted'">Approved</span>
                <span class="status pending" v-if="drive['Status'] == 'pending'">Pending</span>
                <span class="status rejected" v-if="drive['Status'] == 'rejected'">Rejected</span>

              </div>
            </td>



          </tr>


        </tbody>
      </table>
    </div>
  </main>


  <div v-for="drive in record">

    <main v-if="record_for == 'Application' && drive['applications'].length > 0" class="main">

      <div class="table-head">
        <div class="control-left">
          <h2 class="title">{{ drive['name'] }} Application</h2>
          <p class="subtitle">Manage Application</p>
        </div>
          
        <div class="control-right">
       
        <button @click="download_data()" class=" btn-download">
          <img src="/src/assets/icons/download.svg">
          Export CSV
        </button>
      
    </div>

      </div>

      <div class="table-body">
        <table class="table">
          <thead>
            <tr>
              <td>Name</td>
              <td>Roll Number</td>
              <td>Branch</td>
              <td>Batch</td>
              <td>Experience</td>
              <td>CGPA</td>
              <td>Contact</td>
              <td>Action</td>

            </tr>
          </thead>
          <tbody>
            <tr v-for="application in drive['applications']">
              <td>
                <div class="user-cell">
                  {{ application['Student Name'] }}
                </div>
              </td>
              <td>
                <div class="user-cell">
                  {{ application['Roll Number'] }}
                </div>
              </td>
              <td>
                <div class="user-cell">
                  {{ application['Branch'] }}
                </div>
              </td>
              <td>
                <div class="user-cell">
                  {{ application['Batch'] }}
                </div>
              </td>
              <td>
                <div class="user-cell">
                  {{ application['Experience'] }}
                </div>
              </td>
              <td>
              
                <div class="user-cell">
                  {{ application['CGPA'] }}
                </div>
              </td>
              <td>
              
                <div class="user-cell">
                  {{ application['Contact'] }}
                </div>
              </td>
              <td>
                <div class="user-cell">
                  <span v-if="application['Status'] == 'pending' ">
                    <button class="btn pending_" @click="updatestatus(application,'shortlist')">
                      Shortlist
                    </button>
                  </span>
                  <span v-if="application['Status'] == 'shortlist'">
                    <button class="btn shortlist" @click="updatestatus(application,'accepted')">
                      Accepted
                    </button>
                  </span>
                  <span class="accepted" v-if="application['Status'] == 'accepted'">
                    Accepted
                  </span>
                  <span class="rejected" v-if="application['Status'] == 'reject'">
                    Rejected
                  </span>
                  <span v-if="application['Status'] != 'accepted' && application['Status'] != 'reject'">
                    <button class="btn rejected_" @click="updatestatus(application,'reject')">Reject</button>

                  </span>
                 



                </div>
              </td>

            </tr>


          </tbody>
        </table>
        <hr>
      </div>
    </main>
  </div>

</template>
<script setup>
import { defineProps, defineEmits, computed } from 'vue';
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
const emit = defineEmits(['create_drive', 'openupper', 'download','updatestatus']);
function download_data() {
  emit('download', props.record_for)
}
const table_keys = computed(() => {
  if (props.record && props.record.length > 0) {
    return Object.keys(props.record[0]);
  }
  return [];
})
function updatestatus(application,key){
  emit('updatestatus',{'info':application,'key':key})
}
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
  background-color: red;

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
  width: 8rem;
  margin-left: 3px;;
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
  z-index: 200;
}

.table-body {
  background: white;
  border-radius: 16px;
  border: 1px solid #edf2f7;
  overflow: hidden;
 
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.02);
  min-height: 90vh;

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
  position: relative;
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

thead {
  background-color: #f8fafc;
  padding: 16px 24px;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #64748b;
  font-weight: 700;
  border-bottom: 1px solid #edf2f7;

}

.btn {
  height: 2rem;
  width: 4rem;
  margin-left: 5px;
  padding: 5px;
  border-radius: 15%;
  cursor: pointer;
  background-color: transparent;
  border: none;

}

.block:hover {
  background-color: #dc2626;
  
  color: white;
  box-shadow: 0 4px 12px rgba(220, 38, 38, 0.2);
  transform: translateY(-2px);
  

}

.unblock {
  background-color: #f0fdf4;
  color: #16a34a;
  border: 1px solid #bbf7d0;
}

.unblock:hover {
  background-color: #16a34a;
  color: white;
  box-shadow: 0 4px 12px rgba(22, 163, 74, 0.2);
  transform: translateY(-2px);
}

.verified {
  position: relative;

}

.verified::before {
  content: '';
  position: absolute;
  top: -15px;
  left: -10px;
  height: 0.5rem;
  width: 0.5rem;
  background-color: yellowgreen;
  border-radius: 50%;

}

.unverified {
  position: relative;

}

.unverified::before {
  content: '';
  position: absolute;
  top: -15px;
  left: -10px;
  height: 0.5rem;
  width: 0.5rem;
  background-color: red;
  border-radius: 50%;

}

.pointer {
  background-color: transparent;
  border: none;
  cursor: pointer;

}

.control-right {
  display: flex;
  align-items: center;


}

.status {
  background-color: red;
  padding: 5px;
  border-radius: 10px;
  font-family: sans-serif;
  font-size: small;
  color: white;
}

.pending {
 
  background-color: rgba(70, 70, 233, 0.509);

}

.approved {
  background-color: rgb(178, 239, 86);
}

.rejected {
  background-color: rgb(237, 144, 144)
}

.pdot::before {
  content: '';
  position: absolute;
  height: 0.5rem;
  width: 0.5rem;
  top: -15px;
  left: 0;
  background-color: rgba(70, 70, 233, 0.509);
  border-radius: 50%;


}

.adot::before {
  content: '';
  position: absolute;
  height: 0.5rem;
  width: 0.5rem;
  top: -15px;
  left: 0;
  background-color: rgb(178, 239, 86);
  border-radius: 50%;


}

.rdot::before {
  content: '';
  position: absolute;
  height: 0.5rem;
  width: 0.5rem;
  top: -15px;
  left: 0;
  background-color: rgb(237, 144, 144);
  border-radius: 50%;


}
.pending_{
  background-color: rgba(70, 70, 233, 0.509);
  padding:5px;
  border-radius: 10px;
  font-family: monospace;
  color: white;
}
.pending_:hover{
  background-color: rgba(70, 70, 233, 0.623);
  transform: scale(1.01);

}
.shortlist{
  background-color: rgb(178, 239, 86);
  padding:5px;
  border-radius: 10px;
  font-family: monospace;
  color: white;
  
}
.accepted{
  background-color: rgb(50, 190, 85);
  padding:5px;
  border-radius: 10px;
  font-family: monospace;
  color: white;
}
.rejected{
  padding:5px;
  border-radius: 10px;
  font-family: monospace;
  color: white;

}
.rejected_{
  background-color: rgb(237, 144, 144);
  padding:5px;
  border-radius: 10px;
  font-family: monospace;
  color: white;
}
</style>