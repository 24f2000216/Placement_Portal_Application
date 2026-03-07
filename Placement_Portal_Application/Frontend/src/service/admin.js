import api from '@/service/api.js'
const adminservice = {
    async get_student(){
       
        const response = await api.get('/admin/Student')
        console.log("This is From Store");
        console.log(response.data);
        return response.data;
    },
     async get_company(){
        const response = await api.get('/admin/Company')
        console.log(response.data);
        return response.data;
    },
     async get_placement(){
        const response = await api.get('/admin/Drives')
        console.log(response.data);
        return response.data;
    },
     async get_application(){
        const response = await api.get('/admin/Application')
        console.log(response.data);
        return response.data;
    },
    async block(key,role){
       
        const response = await api.patch(`/admin/${role}/${key}`);
        return response.data;
    },
    async verify_company(id){
        console.log('this is in service')
        console.log(id);;
        const response = await api.patch(`admin/verify/${id}`);
        return response.data;

    },
    async search(role,key){
        console.log('admin service');
        console.log(role,key);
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

      }

}
export default adminservice
