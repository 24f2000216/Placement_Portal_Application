from flask import Flask,jsonify
from flask_security import Security,SQLAlchemyUserDatastore
from model import db,User,Role,user_datastore
from config import config
from flask_cors import CORS
from flask_jwt_extended import JWTManager

security=Security()
jwt=JWTManager()
def created_app():
    app=Flask(__name__)
    CORS(app)
    app.config.from_object(config)
    db.init_app(app)
    jwt.init_app(app)


    security=Security(app,user_datastore,register_blueprint=False)
   

    from controller import auth,admin,company
    app.register_blueprint(company)
    app.register_blueprint(auth)
    app.register_blueprint(admin)
    return app
app=created_app()

@jwt.invalid_token_loader
def invalid_token_callback(error):
    print(f"JWT Error: {error}") # This will print to your terminal
    return jsonify({"msg": "Invalid token", "error": error}), 422

with app.app_context():
    
   
    db.create_all()
    #check if the admin role is cretae or not and if it is not created create it
    user_datastore.find_or_create_role(name='Admin',description='The Super User of The Application Having All Access')

    #now make Admin user If it Don't Exist
    if not user_datastore.find_user(email='admin@gmail.com'):
        user_datastore.create_user(
            email='admin@gmail.com',
            password='admin',
            roles=[user_datastore.find_role('Admin')]
        )
    #noe crete role's like student and companies also at start at one place for modularity
    user_datastore.find_or_create_role(name='Student',description='The Student Of the Institute. Will Be Applying For Placement Drive')
    user_datastore.find_or_create_role(name='Company',description='The Company Comming Too Institute to Recurite Student')

    db.session.commit()

    if __name__=='__main__':
        app.run()