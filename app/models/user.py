from app.extensions import db
from hashlib import sha512


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(8), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

    def hash_password(self, password) -> None:
        self.password = sha512(password.encode('utf-8')).hexdigest()

    def check_password(self, password) -> bool:
        return sha512(password.encode('utf-8')).hexdigest() == self.password

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
        }
