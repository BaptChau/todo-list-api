from flask import Blueprint

todos = Blueprint('todos', __name__)

@todos.route('/todos', methods=['GET'])
def todos_index():
    pass

@todos.route('/todos/<todo_id>', methods=['GET'])
def todos_detail(todo_id: int):
    pass

@todos.route('/todos', methods=['POST'])
def todos_create():
    pass

@todos.route('/todos', methods=['PUT'])
def todos_update():
    pass

@todos.route('/todos', methods=['DELETE'])
def todos_delete():
    pass
