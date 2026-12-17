<template>
  <div class="main-container">
   
    <div class="box-1">
      <div class="sub-box">
      
        <canvas ref="chartA"></canvas>
        <h4>{{show.chart_1}}</h4>
      </div>
      <div class="sub-box">
        
        <canvas ref="chartB"></canvas>
        <h4>{{show.chart_2}}</h4>
      </div>
    </div>
   
    <div class="box-2">
     
      <div class="sub-box">
         
        <canvas ref="chartC"></canvas>
        <h4>{{show.chart_3}}</h4>
      </div>
      <div class="sub-box">
    
        <canvas ref="chartD"></canvas>
        <h4>{{show.chart_4}}</h4>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onUnmounted, ref, watch,computed, defineProps } from 'vue';
import { Chart } from 'chart.js/auto';

const prop = defineProps({
  data: { required: true 

  },
  role :{
    required:true,

  }
});

const title ={
  'Admin':{'chart_1':'Number of Application Per Placement Drive','chart_2':'Number of Student Per Branch','chart_3':'Number of Student Per Batch','chart_4':'Application Status Distribution'},
  'Student':{'chart_1':'Application Status Distribution','chart_2':'Applications By Job Type','chart_3':'Eligible Drives By Job Type','chart_4':'CGPA Distribution'},
  'Company':{'chart_1':'Number of Application Per Placement Drive','chart_2':'Number of Application Per Job Type','chart_3':'Distribution of Drive Status','chart_4':'Distribution of Application Status'}
}

const show = computed (() =>{
  if(prop.role == 'Admin'){
    return title.Admin
  }else if (prop.role == 'Student'){
    return title.Student;
  }else{
    return title.Company;
  }
})

const chartA = ref(null);
const chartB = ref(null);
const chartC = ref(null);
const chartD = ref(null);


let chartInstances = {};

function renderCharts() {
  const configs = [
    { ref: chartA, type: 'bar', key: 'chart_1' },
    { ref: chartB, type: 'doughnut', key: 'chart_2' },
    { ref: chartC, type: 'pie', key: 'chart_3' },
    { ref: chartD, type: 'line', key: 'chart_4' }
  ];

  configs.forEach(config => {
    const canvas = config.ref.value;
    if (!prop.data || !canvas) return;

    const chartData = prop.data[config.key];
    if (!chartData) return;

    if (chartInstances[config.key]) {
      chartInstances[config.key].destroy();
      chartInstances[config.key] = null;
    }

    chartInstances[config.key] = new Chart(canvas, {
      type: config.type,
      data: {
        labels: chartData.labels,
        datasets: [{
          label: 'System Count',
          data: chartData.values,
          backgroundColor: [
            '#4f46e5', '#10b981', '#f59e0b', '#ef4444',
            '#3b82f6', '#6366f1', '#22c55e', '#eab308'
          ]
        }]
      },
      options: {
        maintainAspectRatio: false,
        responsive: true,
        animation: {
          duration: 0
        }
      }
    });
  });
}

watch(() => prop.data, (newVal) => {
  if (newVal) renderCharts();
}, { immediate: true });

onUnmounted(() => {
  Object.values(chartInstances).forEach(chart => {
    if (chart) chart.destroy();
  });
  chartInstances = {};
});
</script>

<style scoped>
.main-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
  padding: 20px;
}

.box-1, .box-2 {
  display: flex;
  justify-content: center;

}

.sub-box {
  background-color: transparent;

  border-radius: 8px;
  padding: 15px;
  min-height: 300px;   
  
  width: 100%;   
  height: 350px !important;
  border:1px solid var(--slate-200);
  margin:5px;
 
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);

}

.sub-box canvas {
  width: 100% ;   
  height: 100% ; 
}

@media (max-width: 768px) {
  .box-1, .box-2 {
    flex-direction: column;
  }
}
h4{
  font-family: var(--font);
  color: var(--slate-500);
  font-size: 0.85rem;
  margin-top: 10px;
  display:inline-block;

  height:3rem;
  padding-top: 20px;
}
</style>