import api from '@/service/api.js'
const adminservice = {
    async get_student(){
       
        const response = await api.get('/admin/Student')
       
        return response.data;
    },
     async get_company(){
        const response = await api.get('/admin/Company')
       
        return response.data;
    },
     async get_placement(){
        const response = await api.get('/admin/Drives')
     
        return response.data;
    },
     async get_application(){
        const response = await api.get('/admin/Application')
       
        return response.data;
    },
    async block(key,role){
       
        const response = await api.patch(`/admin/${role}/${key}`);
        return response.data;
    },
    async verify(id,key){
       
        const response = await api.patch(`admin/verify/${key}/${id}`);
        return response.data;

    },
    async search(role,key){
       
        const response = await api.get(`admin/search`,{
            params:{
            'role':role,
            'key':key
    }});
        return response.data;

    },
    async download(role){
        const response = await api.get(`admin/download`,{
            params:{
            'role':role,
        }}
    );
    const url = window.URL.createObjectURL(new Blob([response.data]))

    const link = document.createElement("a")

    link.href = url
    link.setAttribute("download", `${role.toUpperCase()}_Report.csv`)

    document.body.appendChild(link)

    link.click()

    link.remove()

      },
   

}
export default adminservice
