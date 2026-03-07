from flask_jwt_extended import create_access_token,jwt_required,get_jwt
from flask_restful import Resource,Api
from flask import Blueprint,request,jsonify,current_app,send_file
from flask_security.utils import verify_password
from helper import check_credential,create_user,create_student,create_company,get_info,download,role
from model import db,User,Role,Student,Company,Placement_Drive,Application
import io
import pandas as pd
auth=Blueprint('auth',__name__)
auth_api=Api(auth)

admin=Blueprint('admin',__name__)
admin_api=Api(admin)

student=Blueprint('student',__name__)
student_api=Api(student)

company=Blueprint('company',__name__)
company_api=Api(company)

class Login(Resource):
    def post(self):
        print(request.get_json())
        data=request.get_json()
        check=check_credential(data,['email','password'])
        if check['status_code'] == 0  :
            user=User.query.filter_by(email = check['data']['email']).first()
           
            if user:
                if verify_password(check['data']['password'],user.password):
                    print('this is the student info',user.student_info)
                    print('this is the company info ',user.company_info)
                    print('role info',user.roles[0].name)
                    if user.company_info:
                        if not user.company_info.is_verified:
                            return {'status_code':1,'message':'Please Wait Company is Not Verified Till Now'}
                        if not user.company_info.is_blocked:
                            return {'status_code':1,'message':'You Are Blocked By The Admin'}
                        else:
                            token=create_access_token(identity=str(user.id),additional_claims={'role':'Company'})
                            return {
                            'status_code':0,
                            'token': token,
                            'User':{
                                'id': user.id,
                                'role': 'Company'
                            }}
                    elif user.student_info:
                        if user.student_info.is_blocked:
                            return {'status_code':1,'message':'Permission Denied'}
                        token=create_access_token(identity=str(user.id),additional_claims={'role':'Student'})
                        
                        return {
                            'status_code':0,
                            'token': token,
                            'User':{
                                'id':user.id,
                                'role': 'Student'
                            }
                        }
                    elif user.roles[0].name == 'Admin':
                        token=create_access_token(identity=str(user.id),additional_claims={'role':'Admin'})
                        return {
                            'status_code':0,
                            'token': token,
                            'User':{
                                'id': user.id,
                                'role': 'Admin'
                            }
                        }
                    else:
                        return {'status_code':1,'message':'Somethins Went Wrong Please try Again'}
                return {'status_code':1,'message':'InValid Password'}
            return {'status_code':1,'message':"User Don't Exist, Please Register First"}
        return {'status_code':1,'message':check['message']}
   
class Register(Resource):

    def post(self):
        print('get post request')
        print(request.get_json())
        check=check_credential(request.get_json(),['email','password','role'])
        if check['status_code'] == 0:
            print('pass first check')

            if check['data']['role'] == 'Student':
                print('request is for student')
                check=check_credential(check['data'],['user_name','name','gender','state','pin','roll_number','cgpa','github_link','linkdln_link','city','experience','age','branch','batch'])                           
                if check['status_code'] == 0 :   
                    print('again pass chek')                         
                    new_student=create_student(check['data'])
                    if new_student['status_code'] == 0 :
                        return {'status_code':0,'message':"Student Created Successfully"}
                    else:
                       return {'status_code':1,"message":new_student['message']}
                return {'status_code':1,"message":check['message']}
            
            check=check_credential(check['data'],['company_name','company_website','company_location','company_type','company_hr','company_description','company_hr_contact'])
            if check['status_code'] == 0 :  
                print(check['data'])              
                new_company=create_company(check['data'])
                if new_company['status_code'] == 0 :
                    return {'status_code':0,'message':"Comapny Created Successfully"}
                else:
                    return {'status_code':1,"message":new_company['message']}            
            return {'status_code':1,"message":check['message']}
            
        return {'status_code':1,"message":check['message']}
            
class Admin(Resource):
    @jwt_required()
    def get(self,info):
        role_checking=role('Admin','',get_jwt())
        if role_checking['status_code'] == 1:
            return role_checking
        if info == 'Student':
            students=get_info(Student.query.all(),'Student')
            batches=[]
            female_count=0
            toppers=0
            for student in Student.query.all():
                if student.batch not in batches:
                    batches.append(student.batch)
            for student in Student.query.all():
                if student.gender == 'Female':
                    female_count+=1
            for student in Student.query.all():
                if student.cgpa >= 9:
                    toppers+=1
            base_card={'Total Students':len(students),"Total Batches":len(batches),"Female Student":female_count,"Above 9 CGPS":toppers}
    
            return {
                'Students':students,
                'Cards':base_card,
            }
        elif info == 'Company':
            print('here i am')
            print(Company)
            print('no its no')
            companies=get_info(Company.query.all(),'Company')
            types=[]
            for company in Company.query.all():
                if company.company_type not in types:
                    types.append(company.company_type)
            base_card={'Total Companies':len(companies),"Sectors":len(types)}
            return {
                'Companies':companies,
                'Cards':base_card,
            }
        elif info == 'Drives':
            placemnt_drives=get_info(Placement_Drive.query.all(),'Placement')
            return{
                'Placement Drive':placement_drives
            }
        else:
            application=get_info(Application.query.all(),'Application')
            return{
                'Application':application
                }
    @jwt_required()
    def patch(self,role_key,id):
        role_checking=role('Admin','',get_jwt())
        if role_checking['status_code'] == 1:
            return role_checking
        if role_key =='Student':
            student=Student.query.filter_by(id=id).first()
            if student.is_blocked:
                student.is_blocked =False
            else:
                student.is_blocked=True
        else:
            company=Company.query.filter_by(id=id).first()
            print('inside company')
            if company.is_blocked:
                print('inside loop')
                company.is_blocked=False
            else:
                company.is_blocked=True
        db.session.commit()
       
        return {'status_code':0,'message':'Success'}
        
    
class AdminCheck(Resource):
    @jwt_required()
    def get(self):
        role_checking=role('Admin','',get_jwt())
        if role_checking['status_code'] == 1:
            return role_checking
        role_key=request.args.get('role')
        key=request.args.get('key')
        print('it si working')
        print(role,key)
        if role_key == 'Student':
            student= Student.query.filter_by(id=key).first() or Student.query.filter_by(user_name=key).first()
            if student:
                return {'status_code':0,'data':student.info()}
            else:
                return {'status_code':1}

        elif role_key == 'Company':
            company = Company.query.filter_by(id=key).first() or Company.query.filter_by(company_name = key).first()
            if company:
                return {'status_code':0,'data':company.info()}
            else:
                return {'status_code':1}
        elif role_key == 'Drive':
            drive = Placement_Drive.query.filter_by(id=key).first()
            if drive:
                return {'status_code':0,'data':drive.info()}
            else:
                return {'status_code':1}
        else:
            application=Application.query.filter_by(id=key).first()
            if application :
                return {'status_code':0,'data':application.info()}
            else:
                return {'status_code':1}
    @jwt_required()
    def patch(self,id):
        role_checking=role('Admin','',get_jwt())
        if role_checking['status_code'] == 1:
            return role_checking
        print('request reach')
        company=Company.query.filter_by(id=id).first()
        print('company found')
        if company:
            company.is_verified=True
            print(company.is_verified)
            db.session.commit()
            return {'status_code':0,'message':'success'}
        return {'status_code':1,'message':'Something Went Wrong'}
        
                
class Admin_Download(Resource):
    @jwt_required()
    def get(self):
        role_checking=role('Admin','',get_jwt())
        if role_checking['status_code'] == 1:
            return role_checking
        role_key=request.args.get('role')
        if role_key == 'Student':
            result=download('Student')
            print(result)
            df=pd.DataFrame(result)
        elif role_key == 'Company':
            result=download('Company')
            df=pd.DataFrame(result)
        elif role_key =='Drive':
            result=download('Drive')
            df=pd.DataFrame(result)
        else:
            result=download('Application')
            df=pd.DataFrame(result)
        buffer = io.BytesIO()
        df.to_csv(buffer,index=False)
        buffer.seek(0)
        return send_file(buffer,mimetype='text/csv',as_attachment=True,download_name=f"{role_key.upper()}.csv")


class Company_API(Resource):
    @jwt_required()
    def get(self,key):
        role_checking=role('Company',user_id,get_jwt())
        if role_checking['status_code'] == 1:
            return role_checking
        if key == 'placement':
            drives = get_info(Placement_Drive.query.all(),'Placement')
            application=sum(len(drive_.drive) for drive_ in drives)
            pending=sum(1 if application.status == 'Pending' else 0 for application in drive_.drive for drive_ in drives)
            base_card={'Total Drives':len(drive),'Total Application':application,'Pending Appplication':pending}
            return {'Drive':drives,'Cards':base_card}
        elif key == 'application':
            applications=Application.query.al()
            shortlist=sum(1 if application.status == 'Shortlist' else 0 for application in application)
            selected=sum(1 if application.status == 'Selected' else 0 for application in application)
            pending=sum(1 if application.status == 'Pending' else 0 for application in application)
            rejected=sum(1 if application.status == 'Rejected'else 0 for application in application)
            base_card={'Shortlisted Application':len(shortlist),'Selected Application':selected,'Pending Application':pending,'Rejected Application':rejected}
            return {'Application':applications,'Cards':base_card}
        else:
            pass 
    def post(self):
        data=request.get_json()
        print('getting request',data)
        check=check_credential(data,['Title','Description','Salary','Location','Job_Type','Eligibility_CGPA','Skill_Required','Deadline'])
        if check['status_code'] == 0:
            drive=Placement_Drive(title= check['Title'],description=check['Description'],salary=check['Salary'],location=check['Location'],job_type=check['Job_Type'],eligibility_cgpa=check['Eligibility_CGPA'],skill_required=check['Skill_Required'],deadline=check['Deadline'])
            db.session.add(drive)
            db.session.commit()
            return {'status_code':0}
        print(check)
        return check
            
auth_api.add_resource(Login,'/login')
auth_api.add_resource(Register,'/register')     

admin_api.add_resource(Admin,'/admin/<string:info>','/admin/<string:role_key>/<int:id>')
admin_api.add_resource(AdminCheck,'/admin/verify/<int:id>','/admin/search')
admin_api.add_resource(Admin_Download,'/admin/download')

company_api.add_resource(Company_API,'/company','/company/<string:info>')