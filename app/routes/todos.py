from flask import Blueprint

todos_bp = Blueprint('todos', __name__)

@todos_bp.route('/todos', methods=['GET'])
def todos_index():
    pass

@todos_bp.route('/todos/<todo_id>', methods=['GET'])
def todos_detail(todo_id: int):
    pass

@todos_bp.route('/todos', methods=['POST'])
def todos_create():
    pass

@todos_bp.route('/todos', methods=['PUT'])
def todos_update():
    pass

@todos_bp.route('/todos', methods=['DELETE'])
def todos_delete():
    pass
