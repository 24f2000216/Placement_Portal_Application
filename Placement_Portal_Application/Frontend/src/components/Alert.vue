<template>
    <div class="alert" :style="{backgroundColor:bgc}">
        <span class="alert-message" :style="{color:textc}">
            <div v-show="alert.status_code == 0" class="succes">
                {{ alert.message }}
            </div>
            <div v-show="alert.status_code == 1" class="error">
                {{ alert.message }}
            </div>
        </span>
        <button class="btn"  @click="$emit('reset')">
            <img :src="cross" class="icon">
               
            </img>
        </button>
    </div>

</template>
<script setup>

import { defineProps,computed } from 'vue';
const cross = '/src/assets/icons/x.svg';
const props=defineProps({
    alert :{
        type:Object,
        required:true
    }
});
const bgc = computed(() =>{
    if(props.alert.status_code == 0){
        return '#effff1';
    }else{
        return '#fff5f5';
    };
});
const textc = computed(() => {
    if(props.alert.status_code == 0){
        return '#00802f';
    }else{
        return '#db0000';
    };
});
</script>
<style>
.alert{
    width:90%;
    height:40px;
    margin:30px;
    background-color: white;
    display: flex;
    justify-content: space-between;
    padding:5px;
    border-radius: 10px;

    
}
.alert-message{
    margin-left: 15px;
    
    text-align: center;
    font-weight:400;
    font-size: large;
     font-family: 'Segoe UI', Roboto, sans-serif;
    width:93%;
    border-radius: 10px;


}
.btn{
    background: transparent;
    border: none;
    cursor: pointer;

}
.icon{
    width: 2rem;
}

</style>