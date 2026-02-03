# src/config/settings.py
import os, json
import urllib.request

def get_secret(secret_name):
    if not os.getenv('AWS_LAMBDA_FUNCTION_NAME'):
        return None
    
    try:
        headers = {
            'X-Aws-Parameters-Secrets-Token': os.getenv('AWS_SESSION_TOKEN')
        }
        url = f'http://localhost:2773/secretsmanager/get?secretId={secret_name}'
        req = urllib.request.Request(url, headers=headers)
        response = urllib.request.urlopen(req)
        return json.loads(json.loads(response.read())['SecretString'])
    except Exception:
        return None

# Cargar secretos
_secrets = get_secret(os.getenv('DB_SECRET_NAME', 'my-app/db')) or {}

class Config:
    # ===========================================
    # CORE
    # ===========================================
    FLASK_ENV = os.getenv('FLASK_ENV', 'production') or 'production'
    ADMIN_SECRET_KEY = os.getenv('ADMIN_SECRET_KEY', 'dev-secret-key-change-in-production')

    # ===========================================
    # DATABASE
    # ===========================================
    DB_HOST = _secrets.get('host') or os.getenv('DB_HOST', 'localhost')
    DB_USER = _secrets.get('username') or os.getenv('DB_USER', 'root')
    DB_PASSWORD = _secrets.get('password') or os.getenv('DB_PASSWORD', '')
    DB_PORT = int(_secrets.get('port') or os.getenv('DB_PORT', '3306'))
    DB_DATABASE = _secrets.get('database') or os.getenv('DB_DATABASE', 'test')

    # ===========================================
    # LOGGING
    # ===========================================
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'ERROR')
    
    # ===========================================
    # CORS
    # ===========================================
    CORS_ORIGINS = [o.strip() for o in os.getenv("CORS_ORIGINS", "").split(",") if o.strip()] or ["https://mydomain.com"]

    # ===========================================
    # VALIDATION
    # ===========================================
    @staticmethod
    def validate():
        if Config.FLASK_ENV == 'production':
            if Config.DB_HOST is None:
                return
