import os
from dotenv import load_dotenv
from datetime import timedelta

load_dotenv()
class config():
    DEBUG=os.environ.get('DEBUG')
    SQLALCHEMY_DATABASE_URI=os.environ.get('SQLALCHEMY_DATABASE_URI')
    SQLALCHEMY_TRACK_MODIFICATIONS=os.environ.get('SQLALCHEMY_TRACK_MODIFICATION')

    ##flask security config
    SECRET_KEY=os.environ.get('SECRET_KEY')
    SECURITY_PASSWORD_SALT=os.environ.get('SECURITY_PASSWORD_SALT')
    SECURITY_AUTHENTICATION_HEADER=os.environ.get('SECURITY_AUTHENTICATION_HEADER')
    SECURITY_AUTHENTICATION_METHOD=os.environ.get('SECURITY_AUTHENTICATION_METHOD')

    expire_time=int(os.environ.get('JWT_TOKEN_EXPIRES'))
    JWT_TOKEN_EXPIRES=timedelta(minutes=expire_time)
    JWT_SECRET_KEY=os.environ.get('JWT_SECRET_KEY')



