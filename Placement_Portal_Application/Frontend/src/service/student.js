import api from '/src/service/api.js'
const studentservice={
    async dashboard(user_id){
        const response = await api.get(`student/dashboard/${user_id}`)
       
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
        console.log('thsis  teh datai sam reciving from teh backend for application of student')
        console.log(response.data)
        return response.data;
    },
    async apply(id,user_id){
        console.log('is applying')
        const response = await api.post(`student/${user_id}/${id}`);
         console.log(response.data)
        return response.data;
       
    },
    async profile(user_id){
        const response = await api.get(`student/profile/${user_id}`);
        return response.data;
    },
    async search(user_id,id){
        const response=await api.get(`student/search/${user_id}/${id}`)
        console.log(response.data);
        return response.data;
    },
    async download(user_id){
        console.log('student download in store')
        console.log(user_id)
        const response = await api.get(`student/download/${user_id}`)
        console.log(response.data)
       
        const url = window.URL.createObjectURL(new Blob([response.data]))
        const link = document.createElement("a")
        link.href = url
        link.setAttribute("download", `User_Report.csv`)
        document.body.appendChild(link)
        link.click()
        link.remove()
        
    }
}
export default studentservice