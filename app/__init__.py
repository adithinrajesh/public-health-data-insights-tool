# app/__init__.py
import os

from flask import Flask
from src.logging_setup import logger
from .routes import main_bp, crud_bp

def create_app():
    logger.info("Creating Flask application")

    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-only-change-me')

    app.register_blueprint(main_bp)
    app.register_blueprint(crud_bp)

    logger.info("Flask application created and routes registered")
    return app
