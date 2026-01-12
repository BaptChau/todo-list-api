from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.routes.admin import admin_bp
from app.routes.todos import todos_bp

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///instance/todos-db.db'
    db.init_app(app)
    app.register_blueprint(admin_bp)
    app.register_blueprint(todos_bp)
    return app