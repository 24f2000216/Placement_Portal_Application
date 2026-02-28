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
    student_info=db.relationship('Student',back_populates='credintials')
    company_info=db.relationship('Company',back_populates='credintials')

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
    
    education=db.Column(db.String,nullable=False)
    skills=db.Column(db.String,nullable=True)
    branch=db.Column(db.String,nullable=True)
    experience=db.Column(db.Integer,nullable=False)
    age=db.Column(db.Integer,nullable=False)
    contact=db.Column(db.Integer,unique=True,nullable=False)

    

    user_id=db.Column(db.Integer,db.ForeignKey('user.id'))
    credintials=db.relationship('User',back_populates='student_info')
    application=db.relationship('Application',back_populates='student_info')




class Company(db.Model):
    __tablename__='company'
    id=db.Column(db.Integer,primary_key=True)
    profile_name=db.Column(db.String,nullable=False)
    sector=db.Column(db.String,nullable=False)
    description=db.Column(db.String,nullable=False)
    location=db.Column(db.String,nullable=False)
    website_link=db.Column(db.String,nullable=True)
    contact=db.Column(db.Integer,unique=True,nullable=False)

    user_id=db.Column(db.Integer,db.ForeignKey('user.id'))
    credintials=db.relationship('User',back_populates='company_info')
    drive=db.relationship('Placement_Drive',back_populates='company_info')
    
class Placement_Drive(db.Model):
    __tablename__='placement_drive'
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String,nullable=False)
    position=db.Column(db.String,nullable=False)
    salary=db.Column(db.Float,nullable=False)
    created_date=db.Column(db.DateTime,default=lambda:datatime.now())
    last_date=db.Column(db.DateTime,nullable=False)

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