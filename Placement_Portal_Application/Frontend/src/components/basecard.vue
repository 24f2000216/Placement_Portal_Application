<template >

    <div v-if="current == 'Student' "  class="cards">
        <div class="cards-left">
            <div class="card primary">
                <div class="box">
                    <p class="label">Total Student</p>
                    <h2 class="box-1">{{ cards['Total Students'] }}</h2>
                    <span class="box-2">Student Registered With Us</span>

                </div>
                <div class="stat-icon-box">
                    <img src="/src/assets/icons/tv-minimal.svg">
                </div>
            </div>

            <div class="card warning">
                <div class="box">
                    <p class="label">Total Batches</p>
                    <h2 class="box-1">{{ cards['Total Batches'] }}</h2>
                    <span class="box-2">Current Different Batches</span>
                </div>
                <div class="icon-box">
                    <img src="/src/assets/icons/database.svg">
                </div>
            </div>

        </div>
        <div class="cards-right">

            <div class="card success">
                <div class="box">
                    <p class="label">Female Student</p>
                    <h2 class="box-1">{{ cards['Female Student'] }}</h2>
                    <span class="box-2">Number of Female Student</span>
                </div>
                <div class="icon-box">
                   <img src="/src/assets/icons/chart.svg">
                </div>
            </div>

            <div class="card info">
                <div class="box">
                    <p class="label">Above 9 CGPA</p>
                    <h2 class="box-1">{{ cards['Above 9 CGPS'] }}</h2>
                    <span class="box-2">Topper Till Now</span>
                </div>
                <div class="icon-box">
                    <img src="/src/assets/icons/check-check.svg">
                </div>
            </div>
        </div>
</div>
<div v-if="current == 'Company'"  class="cards">
        <div class="cards-left">
            <div class="card primary">
                <div class="box">
                    <p class="label">Total Company</p>
                    <h2 class="box-1">{{ cards['Total Companies'] }}</h2>
                    <span class="box-2">Company Registered With Us</span>

                </div>
                <div class="icon-box">
                     <img src="/src/assets/icons/check-check.svg">
                </div>
            </div>

            <div class="card warning">
                <div class="box">
                    <p class="label">Sectores</p>
                    <h2 class="box-1">{{ cards['Sectors'] }}</h2>
                    <span class="box-2">Different Sectors</span>
                </div>
                <div class="icon-box">
                    <img src="/src/assets/icons/database.svg">
                </div>
            </div>

        </div>
       
    </div>

<div v-if="current == 'Drve'" class="cards">
        <div class="cards-left">
            <div class="card primary">
                <div class="box">
                    <p class="label">Total Student</p>
                    <h2 class="box-1">{{ cards['Total Students'] }}</h2>
                    <span class="box-2">Student Registered With Us</span>

                </div>
                <div class="icon-box">
                   
                </div>
            </div>

            <div class="card warning">
                <div class="box">
                    <p class="label">Total Batches</p>
                    <h2 class="box-1">{{ cards['Total Batches'] }}</h2>
                    <span class="box-2">Current Different Batches</span>
                </div>
                <div class="icon-box">
                    
                </div>
            </div>

        </div>
        <div class="cards-right">

            <div class="card success">
                <div class="box">
                    <p class="label">Female Student</p>
                    <h2 class="box-1">{{ cards['Female Student'] }}</h2>
                    <span class="box-2">Number of Female Student</span>
                </div>
                <div class="icon-box">
                   
                </div>
            </div>

            <div class="card info">
                <div class="box">
                    <p class="label">Above 9 CGPA</p>
                    <h2 class="box-1">{{ cards['Above 9 CGPS'] }}</h2>
                    <span class="box-2">Topper Till Now</span>
                </div>
                <div class="icon-box">
                   
                </div>
            </div>
        </div>
    </div>


<div v-if="current == 'Application'" class="cards">
        <div class="cards-left">
            <div class="card primary">
                <div class="box">
                    <p class="label">Total Student</p>
                    <h2 class="box-1">{{ cards['Total Students'] }}</h2>
                    <span class="box-2">Student Registered With Us</span>

                </div>
                <div class="icon-box">
                   
                </div>
            </div>

            <div class="card warning">
                <div class="box">
                    <p class="label">Total Batches</p>
                    <h2 class="box-1">{{ cards['Total Batches'] }}</h2>
                    <span class="box-2">Current Different Batches</span>
                </div>
                <div class="icon-box">
                   
                </div>
            </div>

        </div>
        <div class="cards-right">

            <div class="card success">
                <div class="box">
                    <p class="label">Female Student</p>
                    <h2 class="box-1">{{ cards['Female Student'] }}</h2>
                    <span class="box-2">Number of Female Student</span>
                </div>
                <div class="icon-box">
                    
                </div>
            </div>

            <div class="card info">
                <div class="box">
                    <p class="label">Above 9 CGPA</p>
                    <h2 class="box-1">{{ cards['Above 9 CGPS'] }}</h2>
                    <span class="box-2">Topper Till Now</span>
                </div>
                <div class="icon-box">
                   
                </div>
            </div>
        </div>
    </div>

</template>
<script setup>
import { defineProps,computed } from 'vue';
const props = defineProps({
    cards: {
        required: true,
    },
    current: {
        type: String,
        required: true
    }
})

console.log(props.current)
</script>
<style scoped>

.cards {
    width: 100%;
    margin-bottom: 32px;

    padding: 10px;
    background-color: white;
    display: flex;
    align-items: center;
    justify-content: start;


}

.cards-left {
    padding: 1px;
    display: flex;
    align-items: center;

}

.cards-right {
    padding: 1px;
    display: flex;
    align-items: center;
}


.card {
    min-height: 9rem;
    width: 100%;
    padding: 16px;
    border-radius: 16px;
    border: 1px solid #e2e8f0;
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin: 5px;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.card:hover {
    transform: translateY(-4px);
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05);
}


.label {
    font-size: 0.9rem;
    font-weight: 600;
    color: #64748b;
    margin: 0 0 8px 0;
}

.box-1 {
    font-size: 1.8rem;
    font-weight: 700;
    color: #1e293b;
    margin: 0 0 8px 0;
}

.box-2 {
    font-size: 0.75rem;
    font-weight: 500;
    color: #94a3b8;
}

.box-2.positive {
    color: #22c55e;
}


.icon-box {
    width: 48px;
    height: 48px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.4rem;
}


.primary {
    border-top: 4px solid #4f46e5;
}



.primary .icon-box {
    background-color: #eef2ff;
}

.warning {
    border-top: 4px solid #f59e0b;
}

.warning .icon-box {
    background-color: #fffbeb;
}

.success {
    border-top: 4px solid #10b981;
}

.success .icon-box {
    background-color: #ecfdf5;
}



.info {
    border-top: 4px solid #041a24;
}
.info .stat-icon-box {
    background-color: #f0f9ff;
}

@media (max-width:990px) {
    .cards {
        flex-direction: column;
        align-items: start;
        justify-content: center;

    }

    .card {
        height: 10rem;
        width: 12rem;
    }

}
</style>