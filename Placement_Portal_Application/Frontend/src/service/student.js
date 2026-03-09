import api from '/src/service/api.js'
const studentservice={
    async dashboard(){
        const response = await api.get(`student/${user_id}/dashboard`)
       
        return response.data;
    },
    async Drive(user_id){
        console.log('this is the in th drive')
        const response = await api.get(`student/drive/${user_id}`)
        console.log(response.data)
        return response.data;
    },
    async Application(user_id){
        const response = await api.get(`student/application/${user_id}`)
        return response.data;
    },
    async apply(id,user_id){
        console.log('is applying')
        const response = await api.post(`student/${user_id}/${id}`);
         console.log(response.data)
        return response.data;
       
    }
}
export default studentservice