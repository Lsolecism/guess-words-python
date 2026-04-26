from flask import Flask
from flask_session import Session
import routes


def create_app():
    app = Flask(__name__)
    app.register_blueprint(routes.bp)
    return app
