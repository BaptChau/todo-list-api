from app.models.todo import TodoItem


class TodoService:
    TITLE_LENGTH_MIN = 6
    TITLE_LENGTH_MAX = 50
    CONTENT_LENGTH_MIN = 5
    CONTENT_LENGTH_MAX = 100

    @staticmethod
    def validate_title(title: str) -> bool:
        if len(title) > TodoService.TITLE_LENGTH_MIN or len(title) < TodoService.TITLE_LENGTH_MIN:
            return False
        return True

    @staticmethod
    def validate_content(content: str) -> bool:
        if len(content) > TodoService.CONTENT_LENGTH_MIN or len(content) < TodoService.CONTENT_LENGTH_MIN:
            return False
        return True

    @staticmethod
    def create_todo(user_id, title: str, content: str) -> TodoItem:
        pass

    @staticmethod
    def delete_todo(user_id, todo_id) -> TodoItem:
        pass

    @staticmethod
    def edit_todo(user_id, todo_id, title: str, content: str) -> TodoItem:
        pass

    @staticmethod
    def togle_todo(user_id, todo_id) -> TodoItem:
        pass
