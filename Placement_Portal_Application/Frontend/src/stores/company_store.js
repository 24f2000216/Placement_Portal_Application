import { defineStore } from "pinia";
import {ref} from 'vue'
import companyservice from '/src/service/company.js'
const companystore=defineStore('company',()=> {
    const drive_data=ref([]);
    const application_data=ref([]);
    const base_card=ref([]);
    //defin download,search,palcement,application,dashboard
    async function download(user_id,key){
        try{
            const response = await companyservice.download(user_id,key)
        }catch(error){
            console.log(error);
        }
    }
    async function search(user,search_key,key){
        try{
            console.log('in store');
           
            const response = await companyservice.search(user,search_key,key);
            if (response.status_code == 0){
                console.log('response.data')
                return response;
            }else{
                return {'status_code':1};
            };
        }catch(error){
            console.log(error);
        }
    }
    async function placement(user_id){
        try{
            console.log('in placement')
            const response = await companyservice.placement(user_id);
            console.log(response);
            drive_data.value=response.Drive;
            base_card.value=response.Cards;
            console.log(drive_data.value,base_card.value);
        }catch(error){
            console.log(error);

        }
    }
    async function application(user_id){
        try{
            console.log(user_id);
            const response = await companyservice.application(user_id);
            console.log(response)
            application_data.value=response.Application;
            base_card.value=response.Cards;
        }catch(error){
            console.log(error);

        }
    }
    async function dashboard(){
        try{
            const response = await companyservice.dashboard();
            drive_data.value=response.Dashboard;
            base_card.value=response.Cards;
        }catch(error){
            console.log(error);

        }
    }
    async function make_drive(data){
        try{
            const response= await companyservice.make_drive(data);
            const res =await companyservice.placement(response.user_id)
            drive_data.value=res.Drive;
            base_card.value=res.base_card;
            return {'status_code':0}
        }catch(error){
            console.log(error);
        }


    }
    async function updatestatus(id,key,user_id){
        try{
            const response=await companyservice.updatestatus(id,key,user_id)
            console.log(response);
        }catch(error){
            console.log(error)
        }
    }
    return {search,download,updatestatus,make_drive,placement,application,dashboard,base_card,drive_data,application_data}


})
export default companystore