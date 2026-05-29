from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from os import path

db = SQLAlchemy()

DB_NAME = "database.db"

def create_app():

    app = Flask(__name__)

    app.config['SECRET_KEY'] = 'secret123'

    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_NAME}'

    db.init_app(app)

    # LOGIN MANAGER

    login_manager = LoginManager()

    login_manager.login_view = 'auth.login'

    login_manager.init_app(app)

    from .models import User

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))

    # IMPORT BLUEPRINTS

    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    # CREATE DATABASE

    with app.app_context():
        db.create_all()

    return app