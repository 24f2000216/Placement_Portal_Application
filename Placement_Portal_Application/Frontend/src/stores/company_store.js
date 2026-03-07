import { defineStore } from "pinia";
import {ref} from 'vue'
import companyservice from '/src/service/company.js'
const companystore=defineStore('company',()=> {
    const drive_data=ref([]);
    const application_data=ref([]);
    const base_card=ref([]);
    //defin download,search,palcement,application,dashboard
    async function download(key){
        try{
            const response = await companyservice.download(key)
        }catch(error){
            console.log(error);
        }
    }
    async function search(role,key){
        try{
            const response = await companyservice.search(role,key);
            if (response.status_code == 0){
                return response;
            }else{
                return {'status_code':1};
            };
        }catch(error){
            console.log(error);
        }
    }
    async function placement(){
        try{
            const response = await companyservice.placement();
            drive_data.value=response.Drive;
            base_card.value=response.Cards;
        }catch(error){
            console.log(error);

        }
    }
    async function application(){
        try{
            const response = await companyservice.application();
            drive_data.value=response.Application;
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
        const response=companyservice.make_drive(data)


    }
    return {search,download,make_drive,placement,application,dashboard,base_card,drive_data,application}


})
export default companystore