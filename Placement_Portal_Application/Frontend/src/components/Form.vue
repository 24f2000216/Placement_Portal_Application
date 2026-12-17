<template>
  <div v-if="upper === 'Student' && !form" class="form-container">
    <div class="form-header">
      <div>
        <h2>Student Details</h2>
        <p>Check student details</p>
      </div>
      <div>
        <button class="close" @click="$emit('removeupper')">
          <img src="/src/assets/icons/x.svg" alt="Close" />
        </button>
      </div>
    </div>

    <form class="styled-form" v-if="upper === 'Student' && !form">
      <div class="form-group">
        <label>ID</label>
        <input type="text" :placeholder="viewInfo.id || ''" readonly />
      </div>
      <div class="form-group">
        <label>User Name</label>
        <input type="text" :placeholder="viewInfo.user_name || ''" readonly />
      </div>
      <div class="form-group">
        <label>Name</label>
        <input type="text" :placeholder="viewInfo.name || ''" readonly />
      </div>
      <div class="form-group">
        <label>Roll Number</label>
        <input type="text" :placeholder="viewInfo.roll_number || ''" readonly />
      </div>
      <div class="form-group">
        <label>Batch</label>
        <input type="text" :placeholder="viewInfo.batch || ''" readonly />
      </div>
      <div class="form-group">
        <label>Branch</label>
        <input type="text" :placeholder="viewInfo.branch || ''" readonly />
      </div>
      <div class="form-group">
        <label>CGPA</label>
        <input type="text" :placeholder="viewInfo.cgpa || ''" readonly />
      </div>
      <div class="form-group">
        <label>Gender</label>
        <input type="text" :placeholder="viewInfo.gender || ''" readonly />
      </div>
      <div class="form-group">
        <label>State</label>
        <input type="text" :placeholder="viewInfo.state || ''" readonly />
      </div>
      <div class="form-group">
        <label>City</label>
        <input type="text" :placeholder="viewInfo.city || ''" readonly />
      </div>
      <div class="form-group">
        <label>Contact</label>
        <input type="text" :placeholder="viewInfo.contact || ''" readonly />
      </div>
      <div class="form-group">
        <label>Email</label>
        <input type="text" :placeholder="viewInfo.email || ''" readonly />
      </div>
    </form>
  </div>

  <div v-if="upper === 'Company' && !form" class="form-container">
    <div class="form-header">
      <div>
        <h2>Company Details</h2>
        <p>Verify provided details</p>
      </div>
      <div>
        <button class="close" @click="$emit('removeupper')">
          <img src="/src/assets/icons/x.svg" alt="Close" />
        </button>
      </div>
    </div>

    <form class="styled-form" v-if="upper === 'Company' && !form">
      <div class="form-group">
        <label>ID</label>
        <input type="text" :placeholder="viewInfo.id || ''" readonly />
      </div>
      <div class="form-group">
        <label>Company Name</label>
        <input type="text" :placeholder="viewInfo.company_name || ''" readonly />
      </div>
      <div class="form-group">
        <label>Company Type</label>
        <input type="text" :placeholder="viewInfo.company_type || ''" readonly />
      </div>
      <div class="form-group">
        <label>Company Location</label>
        <input type="text" :placeholder="viewInfo.company_location || ''" readonly />
      </div>
      <div class="form-group">
        <label>HR Name</label>
        <input type="text" :placeholder="viewInfo.company_hr || ''" readonly />
      </div>
      <div class="form-group">
        <label>HR Email</label>
        <input type="text" :placeholder="viewInfo.hr_email || viewInfo.email || ''" readonly />
      </div>
      <div class="form-group">
        <label>HR Contact</label>
        <input type="text" :placeholder="viewInfo.company_hr_contact || ''" readonly />
      </div>
      <div class="form-group">
        <label>Verified</label>
        <input type="text" :placeholder="viewInfo.verified === true ? 'Yes' : 'No'" readonly />
      </div>
      <div v-if="viewInfo.verified !== true" class="form-actions">
        <button
          type="button"
          @click="$emit('verify_company', { id: viewInfo.id, key: 'Company' })"
          class="btn-primary"
        >
          Verify
        </button>
      </div>
    </form>
  </div>

  <div v-if="upper === 'Drive' && !form" class="form-container">
    <div class="form-header">
      <div>
        <h2>Placement Drive Details</h2>
        <p>Verify provided details</p>
      </div>
      <div>
        <button class="close" @click="$emit('removeupper')">
          <img src="/src/assets/icons/x.svg" alt="Close" />
        </button>
      </div>
    </div>

    <form class="styled-form" v-if="upper === 'Drive' && !form">
      <div class="form-group">
        <label>ID</label>
        <input type="text" :placeholder="viewInfo.id || ''" readonly />
      </div>
      <div class="form-group">
        <label>Title</label>
        <input type="text" :placeholder="viewInfo.title || ''" readonly />
      </div>
      <div class="form-group">
        <label>Description</label>
        <input type="text" :placeholder="viewInfo.description || ''" readonly />
      </div>
      <div class="form-group">
        <label>Location</label>
        <input type="text" :placeholder="viewInfo.location || ''" readonly />
      </div>
      <div class="form-group">
        <label>Job Type</label>
        <input type="text" :placeholder="viewInfo.job_type || ''" readonly />
      </div>
      <div class="form-group">
        <label>Skill Required</label>
        <input type="text" :placeholder="viewInfo.skill_required || ''" readonly />
      </div>
      <div class="form-group">
        <label>Salary</label>
        <input type="text" :placeholder="viewInfo.salary || ''" readonly />
      </div>
      <div class="form-group">
        <label>Eligibility CGPA</label>
        <input type="text" :placeholder="viewInfo.eligibility_cgpa || ''" readonly />
      </div>
      <div class="form-group">
        <label>Created Date</label>
        <input type="text" :placeholder="viewInfo.created_date || ''" readonly />
      </div>
      <div class="form-group">
        <label>Deadline</label>
        <input type="text" :placeholder="viewInfo.deadline || ''" readonly />
      </div>
      <div class="form-group">
        <label>Total Applications</label>
        <input type="text" :placeholder="viewInfo.total_application || ''" readonly />
      </div>
    </form>
  </div>

  <div v-if="upper === 'Application' && !form" class="form-container">
    <div class="form-header">
      <div>
        <h2>Application Details</h2>
        <p>Verify provided details</p>
      </div>
      <div>
        <button class="close" @click="$emit('removeupper')">
          <img src="/src/assets/icons/x.svg" alt="Close" />
        </button>
      </div>
    </div>

    <form class="styled-form" v-if="upper === 'Application' && !form">
      <div class="form-group">
        <label>ID</label>
        <input type="text" :placeholder="viewInfo.id || ''" readonly />
      </div>
      <div class="form-group">
        <label>Student Name</label>
        <input type="text" :placeholder="viewInfo.student_name || ''" readonly />
      </div>
      <div class="form-group">
        <label>Roll Number</label>
        <input type="text" :placeholder="viewInfo.roll_number || ''" readonly />
      </div>
      <div class="form-group">
        <label>Company</label>
        <input type="text" :placeholder="viewInfo.company_name || ''" readonly />
      </div>
      <div class="form-group">
        <label>Drive Title</label>
        <input type="text" :placeholder="viewInfo.title || ''" readonly />
      </div>
      <div class="form-group">
        <label>Job Type</label>
        <input type="text" :placeholder="viewInfo.job_type || ''" readonly />
      </div>
      <div class="form-group">
        <label>Location</label>
        <input type="text" :placeholder="viewInfo.location || ''" readonly />
      </div>
      <div class="form-group">
        <label>Salary</label>
        <input type="text" :placeholder="viewInfo.salary || ''" readonly />
      </div>
      <div class="form-group">
        <label>Skill Required</label>
        <input type="text" :placeholder="viewInfo.skill_required || ''" readonly />
      </div>
      <div class="form-group">
        <label>Eligibility CGPA</label>
        <input type="text" :placeholder="viewInfo.eligibility_cgpa || ''" readonly />
      </div>
      <div class="form-group">
        <label>Deadline</label>
        <input type="text" :placeholder="viewInfo.deadline || ''" readonly />
      </div>
      <div class="form-group">
        <label>Applied Date</label>
        <input type="text" :placeholder="viewInfo.applied_date || ''" readonly />
      </div>
      <div class="form-group">
        <label>Status</label>
        <input type="text" :placeholder="viewInfo.status || ''" readonly />
      </div>
    </form>
  </div>

  <div v-if="upper === 'search' && !form" class="form-container">
    <div class="form-header">
      <div>
        <h2>Not Found</h2>
        <p>Please check the entered details</p>
      </div>
      <div>
        <button class="close" @click="$emit('removeupper')">
          <img src="/src/assets/icons/x.svg" alt="Close" />
        </button>
      </div>
    </div>
    <div class="empty-notice" v-if="viewInfo && viewInfo.message">
      <p>{{ viewInfo.message }}</p>
    </div>
  </div>

  <div v-if="upper === 'Drive' && form" class="form-container">
    <div class="form-header">
      <div>
        <h2>Create Drive</h2>
        <p>Fill in details for the new placement drive</p>
      </div>
      <div>
        <button class="close" @click="$emit('removeupper')">
          <img src="/src/assets/icons/x.svg" alt="Close" />
        </button>
      </div>
    </div>

    <form class="styled-form" @submit.prevent="createDrive" v-if="upper === 'Drive' && form">
      <div class="form-group">
        <label for="title">Title</label>
        <input
          id="title"
          v-model="drive_data.Title"
          type="text"
          placeholder="e.g. Summer Hiring 2026"
          required
        />
      </div>
      <div class="form-group">
        <label for="description">Description</label>
        <input
          id="description"
          v-model="drive_data.Description"
          type="text"
          placeholder="Drive description"
          required
        />
      </div>
      <div class="form-group">
        <label for="salary">Salary</label>
        <input
          id="salary"
          v-model="drive_data.Salary"
          type="number"
          placeholder="e.g. 1200000"
          required
        />
      </div>
      <div class="form-group">
        <label for="location">Location</label>
        <input
          id="location"
          v-model="drive_data.Location"
          type="text"
          placeholder="City"
          required
        />
      </div>
      <div class="form-group">
        <label for="job_type">Job Type</label>
        <input
          id="job_type"
          v-model="drive_data.Job_Type"
          type="text"
          placeholder="Full-time / Internship"
          required
        />
      </div>
      <div class="form-group">
        <label for="eligibility">Eligibility CGPA</label>
        <input
          id="eligibility"
          v-model="drive_data.Eligibility_CGPA"
          type="number"
          step="0.1"
          min="0"
          max="10"
          placeholder="e.g. 7.5"
          required
        />
      </div>
      <div class="form-group">
        <label for="skill">Skill Required</label>
        <input
          id="skill"
          v-model="drive_data.Skill_Required"
          type="text"
          placeholder="e.g. JavaScript, React"
          required
        />
      </div>
      <div class="form-group">
        <label for="deadline">Deadline</label>
        <input
          id="deadline"
          v-model="drive_data.Deadline"
          type="date"
          :min="today"
          required
        />
      </div>
      <div class="form-actions">
        <button type="button" class="btn-secondary" @click="$emit('removeupper')">
          Cancel
        </button>
        <button type="submit" class="btn-primary" :disabled="driveLoading">
          {{ driveLoading ? 'Creating...' : 'Create Drive' }}
        </button>
      </div>
    </form>
  </div>

  <div v-if="upper === 'company_profile' && !form" class="form-container">
    <div class="form-header">
      <div>
        <h2>Company Details</h2>
        <p>Check provided details</p>
      </div>
      <div>
        <button class="close" @click="$emit('removeupper')">
          <img src="/src/assets/icons/x.svg" alt="Close" />
        </button>
      </div>
    </div>

    <form class="styled-form" v-if="upper === 'company_profile' && !form">
      <div class="form-group">
        <label>Company Name</label>
        <input type="text" :placeholder="viewInfo.company_name || ''" readonly />
      </div>
      <div class="form-group">
        <label>Company Type</label>
        <input type="text" :placeholder="viewInfo.company_type || ''" readonly />
      </div>
      <div class="form-group">
        <label>Company Location</label>
        <input type="text" :placeholder="viewInfo.company_location || ''" readonly />
      </div>
      <div class="form-group">
        <label>HR Name</label>
        <input type="text" :placeholder="viewInfo.company_hr || ''" readonly />
      </div>
      <div class="form-group">
        <label>HR Email</label>
        <input type="text" :placeholder="viewInfo.hr_email || viewInfo.email || ''" readonly />
      </div>
      <div class="form-group">
        <label>HR Contact</label>
        <input type="text" :placeholder="viewInfo.company_hr_contact || ''" readonly />
      </div>
      <div class="form-group">
        <label>Verified</label>
        <input type="text" :placeholder="viewInfo.verified === true ? 'Yes' : 'No'" readonly />
      </div>
    </form>
  </div>

  <div v-if="upper === 'student_profile' && !form" class="form-container">
    <div class="form-header">
      <div>
        <h2>Student Details</h2>
        <p>Check provided details</p>
      </div>
      <div>
        <button class="close" @click="$emit('removeupper')">
          <img src="/src/assets/icons/x.svg" alt="Close" />
        </button>
      </div>
    </div>

    <form class="styled-form" v-if="upper === 'student_profile' && !form">
      <div class="form-group">
        <label>Student Name</label>
        <input type="text" :placeholder="viewInfo.user_name || viewInfo.name || ''" readonly />
      </div>
      <div class="form-group">
        <label>Email</label>
        <input type="text" :placeholder="viewInfo.email || ''" readonly />
      </div>
      <div class="form-group">
        <label>Roll Number</label>
        <input type="text" :placeholder="viewInfo.roll_number || ''" readonly />
      </div>
      <div class="form-group">
        <label>Branch</label>
        <input type="text" :placeholder="viewInfo.branch || ''" readonly />
      </div>
      <div class="form-group">
        <label>Batch</label>
        <input type="text" :placeholder="viewInfo.batch || ''" readonly />
      </div>
      <div class="form-group">
        <label>Contact</label>
        <input type="text" :placeholder="viewInfo.contact || ''" readonly />
      </div>
    </form>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import companystore from '@/stores/company_store'
import useAuthStore from '@/stores/auth'

const auth = useAuthStore()
const company = companystore()

const KEY_MAP = {
  // backend human-readable key -> snake_case view key
  'User Name': 'user_name',
  'Company Name': 'company_name',
  'Company Type': 'company_type',
  'Company Location': 'company_location',
  'HR Name': 'company_hr',
  'HR Contact': 'company_hr_contact',
  Title: 'title',
  Description: 'description',
  Location: 'location',
  'Job Type': 'job_type',
  'Skill Required': 'skill_required',
  Salary: 'salary',
  'Eligibility CGPA': 'eligibility_cgpa',
  'Eligibility CCGPA': 'eligibility_cgpa',
  'Created Date': 'created_date',
  Deadline: 'deadline',
  'Total Application': 'total_application',
  'Total Applications': 'total_application',
  'Student Name': 'student_name',
  'Roll Number': 'roll_number',
  'Student Experience': 'experience',
  'Student Contact': 'contact',
  'Student CGPA': 'cgpa',
  CGPA: 'cgpa',
  Branch: 'branch',
  Batch: 'batch',
  Contact: 'contact',
  Email: 'email',
  Verified: 'verified',
  Status: 'status',
  id: 'id'
}

const prop = defineProps({
  info: { required: true },
  upper: { type: String, required: true },
  form: { type: Boolean, required: true }
})
const emit = defineEmits(['verify_company', 'removeupper', 'apply', 'create_drive'])

const viewInfo = computed(() => {
  const raw = prop.info || {}
  const out = {}
  for (const [src, dst] of Object.entries(KEY_MAP)) {
    if (dst in out) continue
    if (src in raw && raw[src] !== undefined && raw[src] !== null && raw[src] !== '') {
      out[dst] = raw[src]
    } else if (dst in raw && raw[dst] !== undefined && raw[dst] !== null && raw[dst] !== '') {
      out[dst] = raw[dst]
    }
  }
  // HR email lives under credentials.email on company/student profiles
  if (raw.credentials && raw.credentials.email) {
    out.hr_email = out.hr_email || raw.credentials.email
    out.email = out.email || raw.credentials.email
  }
  if (raw.email) out.email = out.email || raw.email
  if (raw.id !== undefined && raw.id !== null) out.id = raw.id
  return out
})

const drive_data = ref({
  Title: '',
  Description: '',
  Salary: '',
  Location: '',
  Job_Type: '',
  Eligibility_CGPA: '',
  Skill_Required: '',
  Deadline: ''
})
const driveLoading = ref(false)
const today = computed(() => {
  const d = new Date()
  return d.toISOString().split('T')[0]
})

async function createDrive() {
  const payload = {
    Title: drive_data.value.Title,
    Description: drive_data.value.Description,
    Salary: parseFloat(drive_data.value.Salary) || 0,
    Location: drive_data.value.Location,
    Job_Type: drive_data.value.Job_Type,
    Eligibility_CGPA: parseFloat(drive_data.value.Eligibility_CGPA) || 0,
    Skill_Required: drive_data.value.Skill_Required,
    Deadline: drive_data.value.Deadline
  }
  driveLoading.value = true
  try {
    const response = await company.make_drive(payload)
    if (response.status_code === 0) {
      emit('removeupper')
    } else {
      throw new Error(response.message || 'Could not create drive')
    }
  } catch (error) {
    console.error(error)
    // Surface via the parent's alert/toast if available; keep modal open.
  } finally {
    driveLoading.value = false
  }
}
</script>

<style>
.form-container {
  background: #ffffff;
  position: absolute;
  border-radius: 16px;
  border: 1px solid #edf2f7;
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05);
  max-height: 86vh;
  width: 72vw;
  min-width: 320px;
  overflow-y: auto;
  scrollbar-width: none;
  padding-bottom: 24px;
}

.form-header {
  padding: 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  position: sticky;
  top: 0;
  background-color: white;
  border-bottom: 1px solid #edf2f7;
  z-index: 1;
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
  margin: 16px 24px;
  display: flex;
  flex-direction: column;
  gap: 7px;
}

label {
  font-size: 0.85rem;
  font-weight: 600;
  color: #475569;
}

input,
select {
  padding: 10px 14px;
  border-radius: 8px;
  border: 1px solid #e2e8f0;
  font-size: 0.95rem;
  color: #1e293b;
  transition: border-color 0.18s ease, box-shadow 0.18s ease;
  outline: none;
  width: 100%;
}

input:focus,
select:focus {
  border-color: #4f46e5;
  box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.1);
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 24px;
  padding: 0 24px 24px;
}

.btn-primary {
  background-color: #4f46e5;
  color: white;
  padding: 10px 20px;
  border-radius: 8px;
  border: none;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
}

.btn-primary:hover:not(:disabled) {
  background-color: #4338ca;
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-secondary {
  background-color: #f8fafc;
  color: #64748b;
  padding: 10px 20px;
  border-radius: 8px;
  border: 1px solid #e2e8f0;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
}

.btn-secondary:hover:not(:disabled) {
  background-color: #f1f5f9;
}

.close {
  height: 1.7rem;
  width: 2rem;
  background-color: transparent;
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.close img {
  height: 1.7rem;
  width: 2rem;
}

.empty-notice {
  margin: 24px;
  text-align: center;
  color: var(--slate-500);
}

@media (max-width: 900px) {
  .form-container {
    width: 92vw;
    min-width: auto;
    max-height: 88vh;
    left: 4vw;
    right: 4vw;
  }
}
</style>
