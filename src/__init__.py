# src/__init__.py
from flask import Flask
from src.config import Config, setup_logging
from src.api import api_bp

def create_app(config_class=Config):
    """
    Factory de la aplicación Flask.
    """
    config_class.validate()
    app = Flask(__name__)
    app.config.from_object(config_class)

    setup_logging(app)

    # Blueprints
    app.register_blueprint(api_bp, url_prefix='/api/v1')

    return app