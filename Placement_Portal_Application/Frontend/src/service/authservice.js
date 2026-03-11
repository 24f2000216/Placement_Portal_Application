import api from '@/service/api.js'
const authservice = {
    async register(UserData){
        
        const response = await api.post('/register',UserData)
       
        return response;
    },
    async login(credentials){
        const response =await  api.post('/login',{
           'email': credentials.email,
            'password': credentials.password
        });
        return response;

    },
    async logout(user_id,role){
        if(role =='Admin'){
            const response = await api.get(`/admin/logout/${user_id}`)
            return response.data

        }else if(role == 'Company'){
            const response = await api.get(`/company/logout/${user_id}`)
            return response.data

        }else{
            const response = await api.get(`/student/logout/${user_id}`)
            return response.data

        }
    }
};

export default authservice