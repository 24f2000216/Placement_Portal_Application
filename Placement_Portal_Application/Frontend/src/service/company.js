import api from '/src/service/api.js'
const companyservice={
    async dashboard(){
        const response = await api.get('company/dashboard')
        return response.data;
    },
    async placement(){
        const response = await api.get('company/placement')
        return response.data;
    },
    async application(){
        const response = await api.get('company/application')
        return response.data;
    },
    async search(role,key){
        const response = await api.get('/company/search',{
            params:{
                'role':role,
                'key':key
            }
        })
        return response.data;
    },
    async download(key){
        const response = await api.get('/compnay/download',{
            params:{
                'role':key
            }
        })
        const url = window.URL.createObjectURL(new Blob([response.data]))
        const link = document.createElement("a")
        link.href = url
        link.setAttribute("download", `${role.toUpperCase()}_Report.csv`)
        document.body.appendChild(link)
        link.click()
        link.remove()

    },
    async make_drive(data){
        console.log(data)
        const response = await api.post('/company',{
            'Title':data.Tittle,
            'Description':data.Description,
            'Salary':data.Salary,
            'Location':data.Location,
            'Job_Type':data.Job_Type,
            'Eligibility_CGPA':data.Eligibility_CGPA,
            'Skill_Required':data.Skill_Required,
            "Deadline":data.Deadline
        })
    }
}
export default companyservice