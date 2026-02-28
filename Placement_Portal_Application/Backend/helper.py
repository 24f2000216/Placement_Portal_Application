from model import db,User,Role,Student,Company,user_datastore
from flask_security.utils import hash_password
def check_credential(data:dict,keys:list):
    if data:
        if not set(keys).issubset(set(data.keys())) :
            missing_keys=set(keys) - set(data.keys())
            return {'status_code' : 1,"error":f"{missing_keys} Are Not Present"}
        if (None not in data.values()) and ('' not in data.values()):
            return {'status_code' : 0,"data":data}
        
    return {'status_code' : 1,"error":"Check Entered Detail's"}

def create_user(data:dict,role:str):
    message=check_unique((data.get('user_name') or data.get('profile_name')),data['email'],data['contact'],data['role'])
    if message['status_code'] == 0:
        new_user=user_datastore.create_user(
            email = data['email'],
            password = hash_password(data['password']),
            roles = [Role.query.filter_by(name = role).first()]
        )
        return {'status_code':0,"user":new_user}
    return {'status_code':1,'error':message['error']}
        

    return new_user
def create_student(data:dict):
    new_user=create_user(data,'Student')
    if new_user['status_code'] == 0:
        new_student=Student(
            user_name= data['user_name'],
            name= data['name'],
            education = data['education'],
            experience = data['experience'],
            skills= data['skills'],
            age = data['age'],
            branch = data['branch'],
            contact = data['contact'],
            credintials = new_user['user']
        )
        db.session.add(new_student)
        db.session.commit()
        return {'status_code':0,'success':"Student Successfully Created"}
    return new_user
    
def create_company(data:dict):
    new_user=create_user(data,'Company')
    if new_user['status_code'] == 0:
        new_company=Company(
            profile_name= data['profile_name'],
            sector = data['sector'],
            description = data['description'],
            location = data['location'],
            website_link = data['website_link'],
            contact = data['contact'],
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
        return {'status_code':1,'error':"Email Is Alread Registred"}
    
    if role == 'Student':
        instance=Student.query.filter_by(user_name=name).first()
        if instance:
            return {'status_code':1,'error':"User Name is Already Registered"}
        instance=Student.query.filter_by(contact = contact).first()
        if instance :
            return {'status_code':1,'error':"Contact is Already Registered"}
    else:
        instance=Company.query.filter_by(profile_name=name).first()
        if instance:
            return {'status_code':1,'error':"User Name is Already Registered"}

        instance=Company.query.filter_by(contact = contact).first()
        if instance :
            return {'status_code':1,'error':"Contact is Already Registered"}
    return {'status_code':0,'success':"All Credential Are Valid"}