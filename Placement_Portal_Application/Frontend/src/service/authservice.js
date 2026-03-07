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
    logout(){
        const response = api.post('/logout')
        return response;
    }
};

export default authservice