from flask import Flask
from flask_security import Security,SQLAlchemyUserDatastore
from model import db,User,Role
from config import config

def created_app():
    app=Flask(__name__)
    app.config.from_object(config)
    db.init_app(app)

    user_datastore=SQLAlchemyUserDatastore(db,User,Role)
    security=Security(app,user_datastore)

    #from controler import blueprint
    #app.register_blueprint(blueprint)
    return app
app=created_app()

with app.app_context():
    db.create_all()
    if not user_datastore.find_role('admin'):
        user_datastore.create_role(name='admin',description='Super User for the Application')
        if not user_datastore.find_user(email='admin@gmail.com'):
            user_datastore.create_user(
                email='admin@gmail.com',
                password='admin',
                roles=['admin']
            )
   ##some Operation need to be Perform 
    db.session.commit()

    if __name__=='__main__':
        app.run()