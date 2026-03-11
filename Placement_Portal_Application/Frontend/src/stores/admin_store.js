import {ref,reactive,computed} from 'vue'
import { defineStore } from 'pinia'
import adminservice from '/src/service/admin.js'

const adminStore = defineStore('admin',() => {
    const students_data = ref([]);
    const companies_data = ref([]);
    const drives_data = ref([]);
    const applications_data = ref([]);
    const dashboard_data = ref([]);
    const base_card = ref([]);
    async function dashboard(){
        try{
            const response= await adminservice.get_dashboard();
            dashboard_data.value=response;
            
        }catch(error){
            console.log(error);
        }
    }
    async function student(){
        try{
            const response = await adminservice.get_student();
             console.log(response)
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
            drives_data.value=response.Drive;
            base_card.value=response.Cards;
        }catch(error){
            console.log(error);
        }
    };
    async function application(){
        try{
            const response = await adminservice.get_application();
            applications_data.value=response.Application;
            base_card.value=response.Cards;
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
    async function verify(id,key){
        try{
            console.log('i am in admin store noe insdide the fucntion')
            console.log('these are teh parameter i haev for now',id,key)
            const response = await adminservice.verify(id,key);
            console.log(response)
            if (response.status_code == 0 && key=='Company'){
                console.log('get teh repsoen as status code 0')
                const response_ = await adminservice.get_company()
            
                companies_data.value=response_.Companies;
                base_card.value=response_.Cards;
                return {'status_code':0}
            }else if(response.status_code == 0 && key =='verify_drive'){
                const response = await adminservice.get_placement()
                drives_data.value=response.Drive;
                base_card.value=response.Cards;
                return {'status_code':0}

            }
        }catch(error){
            console.log(error);
        }
        };
    async function rejected(id,key){
        try{
            const response=await adminservice.rejected(id,'Rejected');
            if (response.status_code == 0 && key=='Drive'){
                const response = await adminservice.get_placement()
            
                companies_data.value=response.Drives;
                base_card.value=response.Cards;
               
            }
            return {'status_code':0}
        }catch(error){
            console.log(error);
        }
    }
    async function search(search_key,key){
        try{
           console.log('before search in searc')
           console.log(search_key,key)
            const response = await adminservice.search(search_key,key);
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
        }};
   
    return {students_data,verify,dashboard,dashboard_data,search,rejected,download,companies_data,block,drives_data,applications_data,base_card,application,student,company,drive}



});
export default adminStore