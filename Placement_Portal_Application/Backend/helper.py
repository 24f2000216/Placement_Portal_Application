from model import db,User,Role,Student,Company,user_datastore
from flask_security.utils import hash_password
def check_credential(data:dict,keys:list):
    print(data)
    if data:
        if not set(keys).issubset(set(data.keys())) :
            print('missing vale')
            missing_keys=set(keys) - set(data.keys())
            return {'status_code' : 1,"message":f"{missing_keys} Are Not Present"}
        if (None not in data.values()) and ('' not in data.values()):
            print('none value not found')
            return {'status_code' : 0,"data":data}
    print('check_eter details')    
    return {'status_code' : 1,"message":"Check Entered Detail's"}

def create_user(data:dict,role:str):
    message=check_unique((data.get('user_name') or data.get('company_name')),data['email'],(data.get('contact') or data.get('company_hr_contact')),data['role'])
    if message['status_code'] == 0:
        new_user=user_datastore.create_user(
            email = data['email'],
            password = hash_password(data['password']),
            roles = [Role.query.filter_by(name = role).first()]
        )
        return {'status_code':0,"user":new_user}
    return {'status_code':1,'message':message['message']}
        

    return new_user
def create_student(data:dict):
    new_user=create_user(data,'Student')
    if data['gender'].upper() in ['MALE','FEMALE','OTHER']:
        data['gender'] = data['gender'].capitalize()
    else:
        return {'status_code':1,'message':'Invalid Gender'}
    if new_user['status_code'] == 0:
        new_student=Student(
            user_name= data['user_name'],
            name= data['name'],
            gender = data['gender'],
            state = data['state'],
            experience = data['experience'],
            city = data['city'],
            pin = data['pin'],
            roll_number= data['roll_number'],
            cgpa = data['cgpa'],
            github_link = data['github_link'],
            linkdln_link = data['linkdln_link'],
            age = data['age'],
            branch = data['branch'],
            batch = data['batch'],
            contact = data['contact'],
            credintials = new_user['user']
        )
        db.session.add(new_student)
        db.session.commit()
        return {'status_code':0,'message':"Student Successfully Created"}
    return new_user
    
def create_company(data:dict):
    new_user=create_user(data,'Company')
    if new_user['status_code'] == 0:
        new_company=Company(
            company_name= data['company_name'],
            company_type = data['company_type'],
            company_description = data['company_description'],
            company_location = data['company_location'],
            company_website = data['company_website'],
            company_hr = data['company_hr'],
            company_hr_contact = data['company_hr_contact'],

            credintials = new_user['user']
        )
       
        db.session.add(new_user['user'])
        db.session.add(new_company)
        db.session.commit()
        return {'status_code':0,"message":"Comapnay Successfully created"}
    return new_user

def check_unique(name,email,contact,role):
    instance=User.query.filter_by(email=email).first()
    if instance:
        return {'status_code':1,'message':"Email Is Alread Registred"}
    
    if role == 'Student':
        instance=Student.query.filter_by(user_name=name).first()
        if instance:
            return {'status_code':1,'message':"User Name is Already Registered"}
        instance=Student.query.filter_by(contact = contact).first()
        if instance :
            return {'status_code':1,'message':"Contact is Already Registered"}
    else:
        instance=Company.query.filter_by(company_name=name).first()
        if instance:
            return {'status_code':1,'message':"Company Name is Already Registered"}

        instance=Company.query.filter_by(company_hr_contact = contact).first()
        if instance :
            return {'status_code':1,'message':"Contact is Already Registered"}
    return {'status_code':0,'message':"All Credential Are Valid"}

def get_info(sql_object,role):
    data=[]
    if role == 'Student':
        for student in sql_object:
            student_data=student.info()
    
            data.append(student_data)
    elif role == 'Company':
        for company in sql_object:
            company_data=company.info()
            data.append(company_data)
    elif role == 'Placement':
        for placement in sql_object:
            placement_data=placement.info()
            data.append(placement_data)
    else:
        for application in sql_object:
            application_data=application.info()
            data.append(application_data)
    return data

def download(key):
    data=[]
    if key == 'Student':
        for student in Student.query.all():
            row=student.download()
            data.append(row)
        return data

    elif key == 'Company':
        for company in Company.query.all():
            row=company.download()
            data.append(row)
        return data
        
    elif key == 'Drive':
        pass
    else:
        pass
def role(required,user_id,data):
    role=data.get('role')
    if role != required:
        return {'status_code':1,'message':'Permission Denied'}
    if role != 'Admin':
        if user_id != data.get('identity'):
            return {'status_code':1,'message':'Permission Denied'}
    else:
        return {'status_code':0}

    