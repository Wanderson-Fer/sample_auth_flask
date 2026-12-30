""" User model """
from database import db
from flask_login import UserMixin


class User(db.Model, UserMixin):
    """ User model with Auth """
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(40), nullable=False, unique=True)
    password = db.Column(db.String(30), nullable=False)
