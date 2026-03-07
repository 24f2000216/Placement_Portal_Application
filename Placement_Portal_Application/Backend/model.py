from flask_sqlalchemy import SQLAlchemy
from flask_security import UserMixin,RoleMixin
from datetime import datetime
from flask_security import SQLAlchemyUserDatastore

db=SQLAlchemy()

class User(db.Model,UserMixin):
    __tablename__='user'
    id=db.Column(db.Integer,primary_key=True)
    email=db.Column(db.String,unique=True,nullable=False)
    password=db.Column(db.String,nullable=False)
    created_at=db.Column(db.DateTime,default=lambda:datetime.now())
    fs_uniquifier=db.Column(db.String,unique=True,nullable=False)
    active=db.Column(db.Boolean,default=True)

    #later define Relatonship
    roles=db.relationship('Role',secondary='user_roles',back_populates='users')
    student_info=db.relationship('Student',back_populates='credintials',uselist=False)
    company_info=db.relationship('Company',back_populates='credintials',uselist=False)

class Role(db.Model,RoleMixin):
    __tablename__='role'
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String,unique=True,nullable=False)
    description=db.Column(db.String,nullable=False)

    users=db.relationship('User',secondary='user_roles',back_populates='roles')

UserRoles=db.Table(
    'user_roles',
    db.Column('user_id',db.Integer,db.ForeignKey('user.id')),
    db.Column('role_id',db.Integer,db.ForeignKey('role.id')),
)

class Student(db.Model):
    __tablename__='student'
    id=db.Column(db.Integer,primary_key=True)
    user_name=db.Column(db.String,unique=True,nullable=False)
    name=db.Column(db.String,nullable=False)
    gender=db.Column(db.String,nullable=False)
    state=db.Column(db.String,nullable=False)
    city=db.Column(db.String,nullable=False)
    pin=db.Column(db.String,nullable=False)
    roll_number=db.Column(db.String,nullable=False)
    cgpa=db.Column(db.Float,nullable=False)
    github_link=db.Column(db.String,nullable=False)
    linkdln_link=db.Column(db.String,nullable=False)
    branch=db.Column(db.String,nullable=True)
    batch=db.Column(db.String,nullable=False)
    experience=db.Column(db.Integer,nullable=False)
    age=db.Column(db.Integer,nullable=False)
    contact=db.Column(db.Integer,unique=True,nullable=False)
    is_blocked=db.Column(db.Boolean,default=False,nullable=False)
    

    user_id=db.Column(db.Integer,db.ForeignKey('user.id'))
    credintials=db.relationship('User',back_populates='student_info')
    application=db.relationship('Application',back_populates='student_info')

    def info(self):
        return {
            "id":self.id,
            "User Name":self.user_name,
            "Roll Number":self.roll_number,
            "Batch":self.batch,
            "Branch":self.branch,
            "CGPA":self.cgpa,
            "Gender":self.gender,
            "State":self.state,
            "Action":self.is_blocked,

        }
    def download(self):
        return{
            "id":self.id,
            "Email":self.credintials.email,
            "User Name":self.user_name,
            "Name":self.name,
            "Gender":self.gender,
            "Roll Number":self.roll_number,
            "Batch":self.batch,
            "Branch":self.branch,
            "CGPA":self.cgpa,
            "Gender":self.gender,
            "State":self.state,
            "City":self.city,
            "Pin":self.pin,
            "Contact":self.contact,
            "Experiance":self.experience,
            "Age":self.age,
            "Github":self.github_link,
            "linkdln":self.linkdln_link,
            "Blocked Status":self.is_blocked,

        }




class Company(db.Model):
    __tablename__='company'
    id=db.Column(db.Integer,primary_key=True)
    company_name=db.Column(db.String,unique=True,nullable=False)
    company_type=db.Column(db.String,nullable=False)
    company_description=db.Column(db.String,nullable=False)
    company_location=db.Column(db.String,nullable=False)
    company_website=db.Column(db.String,nullable=True)
    company_hr=db.Column(db.String,nullable=False)
    company_hr_contact=db.Column(db.Integer,unique=True,nullable=False)
    is_verified=db.Column(db.Boolean,default=False)
    is_blocked=db.Column(db.Boolean,default=False,nullable=False)

    user_id=db.Column(db.Integer,db.ForeignKey('user.id'))
    credintials=db.relationship('User',back_populates='company_info')
    drive=db.relationship('Placement_Drive',back_populates='company_info')

    def info(self):
        return {
            "id":self.id,
            "Company Name":self.company_name,
            "Type":self.company_type,
            "Location":self.company_location,
            "HR Name":self.company_hr,
            "HR Email":self.credintials.email,
            "HR Contact":self.company_hr_contact,
            "Action":self.is_blocked,
            "Verified":self.is_verified,

        }
    def download(self):
        return {
            "id":self.id,
            "Company Name":self.company_name,
            "Type":self.company_type,
            "Description":self.company_description,
            "Website":self.company_website,
            "Location":self.company_location,
            "HR Name":self.company_hr,
            "HR Email":self.credintials.email,
            "HR Contact":self.company_hr_contact,
            "Blocked Status":self.is_blocked,
            "Verified":self.is_verified,

        }

    
class Placement_Drive(db.Model):
    __tablename__='placement_drive'
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String,nullable=False)
    description=db.Column(db.String,nullable=False)
    job_type=db.Column(db.String,nullable=False)
    location=db.Column(db.String,nullable=False)
    eligibility_cgpa=db.Column(db.Integer,nullable=False)
    skill_required=db.Column(db.String,nullable=False)
    salary=db.Column(db.Float,nullable=False)
    created_date=db.Column(db.DateTime,default=lambda:datatime.now())
    deadline=db.Column(db.DateTime,nullable=False)
   

    company_id=db.Column(db.Integer,db.ForeignKey('company.id'))
    company_info=db.relationship('Company',back_populates='drive')
    application=db.relationship('Application',back_populates='drive')

class Application(db.Model):
    __tablename__='application'
    id=db.Column(db.Integer,primary_key=True)
    applied_date=db.Column(db.DateTime,default=lambda:datetime.now())
    status=db.Column(db.String,default='pending')
    

    student_id=db.Column(db.Integer,db.ForeignKey('student.id'))
    drive_id=db.Column(db.Integer,db.ForeignKey('placement_drive.id'))
    student_info=db.relationship('Student',back_populates='application')
    drive=db.relationship('Placement_Drive',back_populates='application')

   
user_datastore=SQLAlchemyUserDatastore(db,User,Role)