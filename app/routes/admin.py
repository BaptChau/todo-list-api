from flask import Blueprint, request, jsonify

from app.services.auth_service import AuthService

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/register', methods=['POST'])
def register():
    username = request.json.get('username') or request.json.get('name')
    email = request.json['email']
    password = request.json['password']

    user = AuthService.register_user(username, email, password)
    return user
    return jsonify(user.to_dict())


@admin_bp.route('/login', methods=['POST'])
def login():
    pass


@admin_bp.route('/logout', methods=['POST'])
def logout():
    pass
