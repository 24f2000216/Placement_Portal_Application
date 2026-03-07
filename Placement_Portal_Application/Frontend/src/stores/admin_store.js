import {ref,reactive,computed} from 'vue'
import { defineStore } from 'pinia'
import adminservice from '/src/service/admin.js'

const adminStore = defineStore('admin',() => {
    const students_data = ref([]);
    const companies_data = ref([]);
    const drives_data = ref([]);
    const applications_data = ref([]);
    const base_card = ref([]);
    async function student(){
        try{
            const response = await adminservice.get_student();
            console.log(response);
            students_data.value=response.Students;
            base_card.value=response.Cards;
            
        }catch(error){
            console.log(error);
        }
    };
    async function company(){
        try{
            const response = await adminservice.get_company();
            companies_data.value=response.Companies;
           
            base_card.value=response.Cards;
        }catch(error){
            console.log(error);
        }
    };
    async function drive(){
        try{
            const response = await adminservice.get_placement();
            drives_data.value=response.data.Placement;
            base_card.value=response.data.Cards;
        }catch(error){
            console.log(error);
        }
    };
    async function application(){
        try{
            const response = await adminservice.get_application();
            applications_data.value=response.data.Application;
            base_card.value=response.data.Cards;
        }catch(error){
            console.log(error);
        }
    };
    async function block(key,role){
        try{
            const response =await adminservice.block(key,role);
            if (response.status_code == 0){
                if(role == 'Student'){
                const data = await adminservice.get_student()
                console.log('This is Data');
                console.log(data);
                students_data.value=data.Students;
                base_card.value=data.Cards;
               
            }else{
                const response = await adminservice.get_company()
            
                companies_data.value=response.Companies;
                base_card.value=response.Cards;
                
            };
            };
            
        }catch(error){
            console.log(error);
        };
    

    }
    async function verify(id){
        try{
            console.log('It work');
            console.log(id);
            const response = await adminservice.verify_company(id);
            if (response.status_code == 0){
                const response = await adminservice.get_company()
            
                companies_data.value=response.Companies;
                base_card.value=response.Cards;
            }
        }catch(error){
            console.log(error);
        }
        };
    async function search(role,key){
        try{
            console.log('this is  store');
            console.log(role,key);
            const response = await adminservice.search(role,key);
            if (response.status_code == 0){
                return response
            }else{
                return {'status_code':1}
            }
            
        }catch(error){
            console.log(error)
        }
        

    };
    async function download(role){
        try{
            const response = await adminservice.download(role);
        
        }catch(error){
            console.log(error)
        }}
    return {students_data,verify,search,download,companies_data,block,drives_data,applications_data,base_card,application,student,company,drive}



});
export default adminStore