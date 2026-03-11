import api from '/src/service/api.js'
const companyservice={
    async dashboard(user_id){
        const response = await api.get(`company/${user_id}/dashboard`)
        return response.data;
    },
    async placement(user_id){
       
        const response = await api.get(`company/${user_id}/placement`)
       
        return response.data;
    },
    async profile(user_id){
        const response = await api.get(`company/profile/${user_id}`)
        return response.data;

    },
    async application(user_id){
        const response = await api.get(`company/${user_id}/application`)
        console.log('got data for company application')
        console.log(response.data)
        return response.data;
    },
    async search(user,search_key,key){
       
        const response = await api.get('/company/search',{
            params:{
                'user_id':user.id,
                
                'search_key':search_key,
                'key':key
            }
        })
        
        return response.data;
    },
    async download(user_id,key){
        console.log('thisi shte user_id adn key fo the down for the company')
        console.log(user_id,key)

        const response = await api.get('/company/download',{
            params:{
                'user_id':user_id,
                'key':key
            }
        })
        const url = window.URL.createObjectURL(new Blob([response.data]))
        const link = document.createElement("a")
        link.href = url
        link.setAttribute("download", `${key.toUpperCase()}_Report.csv`)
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
            "Deadline":data.Deadline,
            "Company_id":data.company_id,
        });
       
        return response.data;
    },
    async updatestatus(id,key){
        console.log('this is for the reject i am sending request')
        console.log('id',id,'key',key)
        const response = await api.patch(`/company/update_status/${key}/${id}`)
        return response.data;
    }
}
export default companyservice