from flask import Flask, redirect, render_template, request
from flask_sqlalchemy import SQLAlchemy
from models import db
from models.Todo import Todo
from flask_wtf.csrf import CSRFError, CSRFProtect
from config import Config
from routes.todo import todo_bp

app = Flask(__name__)
app.config.from_object(Config)

csrf = CSRFProtect(app)
csrf.init_app(app) #initialize CSRF protection with the app

db.init_app(app) #initialize the database with the app

#  register routes
app.register_blueprint(todo_bp)

if __name__ == '__main__':
    app.run(debug=True)