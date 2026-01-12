from flask import Blueprint, request
import json
admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/register', methods=['POST'])
def register():
    name = request.json['name']
    email = request.json['email']
    password = request.json['password']

    return json.dumps({'name': name, 'email': email, 'password': password})

@admin_bp.route('/login', methods=['POST'])
def login():
    pass
@admin_bp.route('/logout', methods=['POST'])
def logout():
    pass

