# src/__init__.py
from flask import Flask, request, jsonify
from src.config import Config, setup_logging
from src.config.extensions import check_db_connection
from src.api import api_bp

def create_app(config_class=Config):
    """
    Factory de la aplicación Flask.
    """
    config_class.validate()
    app = Flask(__name__)
    app.config.from_object(config_class)
    app.json.sort_keys = False

    try:
        check_db_connection()
    except Exception as e:
        print(f"Error de DB en el inicio: {e}")

    setup_logging(app)

    # CORS
    @app.after_request
    def add_cors_headers(response):
        origin = request.headers.get('Origin')
        
        if "*" in Config.CORS_ORIGINS:
            response.headers['Access-Control-Allow-Origin'] = '*'
        elif origin in Config.CORS_ORIGINS:
            response.headers['Access-Control-Allow-Origin'] = origin
        
        response.headers['Access-Control-Allow-Methods'] = 'GET, OPTIONS'
        response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
        return response

    @app.errorhandler(Exception)
    def handle_exception(e):
        response = jsonify({"error": "Internal Server Error", "message": str(e)})
        response.status_code = 500
        origin = request.headers.get('Origin')
        
        if "*" in Config.CORS_ORIGINS:
            response.headers['Access-Control-Allow-Origin'] = '*'
        elif origin in Config.CORS_ORIGINS:
            response.headers['Access-Control-Allow-Origin'] = origin
        
        return response

    # Blueprints
    app.register_blueprint(api_bp, url_prefix='/catalogos')

    return app
