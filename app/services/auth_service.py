from app.extensions import db
from app.models.user import User


class AuthService:

    @staticmethod
    def register_user(username: str, email: str, password: str):
        user = User(email=email, username=username, password=password)
        user.hash_password(password)
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def authenticate_user(email: str, password: str):
        user = User.query.filter_by(email=email).first()
        if not user or not user.check_password(password):
            return None
        return user
