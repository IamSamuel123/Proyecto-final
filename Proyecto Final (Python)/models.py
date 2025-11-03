from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<User {self.username}>"


class Player(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    api_id = db.Column(db.String(64), unique=True, nullable=True)
    name = db.Column(db.String(200), nullable=False)
    position = db.Column(db.String(80), nullable=True)
    nationality = db.Column(db.String(80), nullable=True)
    team = db.Column(db.String(120), nullable=True)
    photo = db.Column(db.String(300), nullable=True)

    def __repr__(self):
        return f"<Player {self.name}>"
