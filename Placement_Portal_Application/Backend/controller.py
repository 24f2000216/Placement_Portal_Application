from flask_security import login_user,auth_required
from flask_restful import Resource,Api
from flask import Blueprint,request,jsonify,current_app
from flask_security.utils import verify_password
from helper import check_credential,create_user,create_student,create_company
from model import db,User,Role,Student
auth=Blueprint('auth',__name__)
auth_api=Api(auth)



class Login(Resource):
    def post(self):
        check=check_credential(request.get_json(),['email','password'])
        if check['status_code'] == 0  :
            user=User.query.filter_by(email = check['data']['email']).first()
            if user:
                if verify_password(check['data']['password'],user.password):
                    token=user.get_auth_token()
                    login_user(user)
                    return {
                        'Authentication-Token':token,
                        'User':user.email,
                    }
                return {'error':'Invalid Password'},403
            return {'error':"User Don't Exist, Please Register First"}
        return {'error':check['error']}
   
class Register(Resource):

    def post(self):
        check=check_credential(request.get_json(),['email','password','role'])
        if check['status_code'] == 0:
            if check['data']['role'] == 'Student':
                check=check_credential(check['data'],['user_name','name','education','experience','skills','age','branch'])                           
                if check['status_code'] == 0 :                            
                    new_student=create_student(check['data'])
                    if new_student['status_code'] == 0 :
                        return {'message':"Student Created Successfully"}
                    else:
                       return {"error":new_student['error']}
                return {'error':"Something Went Wrong","error_message":check['error']}
            
            check=check_credential(check['data'],['profile_name','sector','description','location','website_link','contact'])
            if check['status_code'] == 0 :  
                print(check['data'])              
                new_company=create_company(check['data'])
                if new_company['status_code'] == 0 :
                    return {'success':"Comapny Created Successfully"}
                else:
                    return {"error":new_company['error']}            
            return {'error':"Something Went Wrong","error_message":check['error']}
            
        return {'error':"Something Went Wrong","error_message":check['error']}
            

auth_api.add_resource(Login,'/login')
auth_api.add_resource(Register,'/register')     
        
