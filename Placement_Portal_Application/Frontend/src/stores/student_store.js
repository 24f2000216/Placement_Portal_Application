import { defineStore } from "pinia";
import {ref} from 'vue'
import studentservice from '/src/service/student.js'
const studentstore=defineStore('student',() =>{
    const placement_data=ref([]);
    const application_data=ref([]);
    const base_card= ref([]);
    const dashboard_data=ref([]);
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
            console.log('this is  the resposen i am getting in the store for application');
            console.log(response);
            console.log(response.Application);
            console.log(response.Cards)
            console.log(application_data);
            console.log(base_card)
            application_data.value=response.Application;
            base_card.value=response.Cards;
            console.log(application_data.value);
            console.log(base_card.value)

        }catch(error){
            console.log(error)
        }
    }
    async function profile(user_id){
        const response=studentservice.profile(user_id);
        return response;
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
    async function search(user_id,id){
        try{
            const response= await studentservice.search(user_id,id);
            console.log(response)
            return response;
        }catch(error){
            console.log(error);
        }
    }
    async function download(user_id){
        try{
            console.log('download in student tore')
            console.log(user_id)
            const response = await studentservice.download(user_id)
            return response;
        }catch(error){
            console.log(error)
        }
    }
    async function dashboard(user_id){
        try{
            console.log('thisis ht the user id')
            console.log(user_id)
            const response = await studentservice.dashboard(user_id);
            dashboard_data.value=response;
        }catch(error){
            console.log(error);
        }
    }
    return {Drive,profile,dashboard,dashboard_data,download,search,placement_data,application_data,Application,apply,base_card}
})
export default studentstore
