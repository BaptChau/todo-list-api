from flask import Flask
from app.extensions import db


def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///instance/todos-db.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    from app.routes.admin import admin_bp
    from app.routes.todos import todos_bp

    app.register_blueprint(admin_bp)
    app.register_blueprint(todos_bp)

    return app
