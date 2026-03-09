import { defineStore } from "pinia";
import {ref} from 'vue'
import studentservice from '/src/service/student.js'
const studentstore=defineStore('student',() =>{
    const placement_data=ref([]);
    const application_data=ref([]);
    const base_card= ref([]);
    async function Drive(user_id){
        try{
            const response= await studentservice.Drive(user_id);
           
            placement_data.value=response.Drive;
            base_card.value=response.Cards;
           

        }catch(error){
            console.log(error)
        }
    }
    async function Application(user_id){
        try{
            const response= await studentservice.Application(user_id);
            console.log(response)
            application_data.value=response.Application;
            base_card.value=response.Cards;

        }catch(error){
            console.log(error)
        }
    }
    async function apply(id,user_id){
        try{
            const response=await studentservice.apply(id,user_id);
            if(response['status_code'] == 0){
                const response_= await studentservice.Drive(user_id);
                placement_data.value=response_.Drive;
                base_card.value=response_.Cards;

            }
        }catch(error){
            console.log(error)
        }
    }
    return {Drive,placement_data,application_data,Application,apply}
})
export default studentstore
