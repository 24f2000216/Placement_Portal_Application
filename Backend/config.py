class config():
    DEBUG=True
    SQLALCHEMY_DATABASE_URI='sqlite:///db.sqlite3'
    SQLALCHEMY_TRACK_MODIFICATIONS=False

    ##flask security config
    SECRET_KEY='your_seceret'
    SECURITY_PASSWORD_SALT='Password_salt'
    SECURITY_AUTHENTICATION_HEADER='Authorization'


