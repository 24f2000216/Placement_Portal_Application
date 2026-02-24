from flask_sqlalchemy import SQLAlchemy
from flask_security import UserMIxin,RoleMixin
from Datetime import datetime

db=SQLAlchemy()

class User(db.Model,UserMixin):
    __tablename__='user'
    id=db.Column(db.Integer,primary_key=True)
    email=db.Column(db.String,unique=True,nullable=False)
    password=db.Column(db.String,nullable=False)

    fs_uniquifier=db.Column(db.String,unique=True,nullable=False)
    active=db.Column(db.Boolean,default=True)

    #later define Relatonship
    user_role=db.relationship('Role',secondary='user_roles',back_populates='users')
    student_info=db.relationship('Stident',back_populates='credintials')
    company_info=db.relationship('Company',back_populates='credintials')

class Role(db.Model,RoleMixin):
    __tablename__='role'
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String,unique=true,nullable=False)
    description=db.Column(db.String,nullable=False)

    users=db.relationship('User',secondary='user_roles',back_populates='user_role')

UserRoles=db.Table(
    'user_roles',
    db.Column(name='user_id',db.Integer,db.ForeignKey('user.id')),
    db.Column(name='role_id',db.ForeignKey('role.id'))


)

class Student(db.Model):
    __tablename__='student'
    id=db.Column(db.Integer,primary_key=True)
    user_name=db.Column(db.String,unique=True,nullable=False)
    name=db.Column(db.String,nullable=False)
    created_at=db.Column(db.DateTime,default=lambda:datetime.now())
    education=db.Column(db.String,nullable=False)
    skills=db.Column(db.String,nullable=True)
    experience=db.Column(db.Integer)
    placed=db.column(db.Boolean,default=False)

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

    user_id=db.Column(db.Integer,db.ForeignKey('user.id'))
    credintials=db.relationship('User',back_populates='company_info')
    vacancies=db.relationship('Vacancy',back_populates='company_info')
    application=db.relationship('Application',back_populates='company_info')

class vacancy(db.Model):
    __tablename__='vacancy'
    id=db.Column(db.integer,primary_key=True)
    name=db.Column(db.String,nullable=False)
    position=db.Column(db.String,nullable=False)
    salary=db.Column(db.Float,nullable=False)
    created_date=db.Column(db.DateTime,default=lambda:datatime.now())
    last_date=db.Column(db.DateTime,nullable=False)

    company_id=db.Column(db.Integer,db.ForeignKey('campany.id'))
    company_info=db.relationship('Company',back_populates='vacancies')

class Application(db.Model):
    __tablename__='application'
    id=db.Column(db.integer,primary_key=True)
    applied_date=db.Column(db.DateTime,default=lambda:datetime.now())
    status=db.Column(db.String,default='pending')

    student_id=db.Column(db.Integer,db.ForeignKey('student_id'))
    company_id=db.Column(db.Integer,db.ForeignKey('company.id'))
    student_info=db.relationship('Student',back_populates='applications')
    company_info=db.relationship('Company',back_populates='applications')

class Placement(db.Model):
    __tablename__='placement'
    id=db.Column(db.Integer,primary_key=True)
    placed_date=db.Column(db.DateTime,default=lambda:datetime.now())
    application=db.Column(db.integer,db.ForeignKey('application.id'))