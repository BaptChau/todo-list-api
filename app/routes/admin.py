from flask import Blueprint

admin = Blueprint('admin', __name__)

@admin.route('/register', methods=['POST'])
def register():
    pass

@admin.route('/login', methods=['POST'])
def login():
    pass
@admin.route('/logout', methods=['POST'])
def logout():
    pass

