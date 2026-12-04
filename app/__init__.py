
from flask import Flask
from app.routes import main
from app.database import init_db


def create_app():
    app = Flask(__name__)

    init_db()

    app.register_blueprint(main)

    return app
