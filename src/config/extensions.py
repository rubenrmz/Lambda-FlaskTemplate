# src/config/extensions.py
import pymysql
from src.config.settings import Config
from contextlib import contextmanager

def get_connection():
    return pymysql.connect(
        host=Config.DB_HOST,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_DATABASE,
        port=Config.DB_PORT,
        cursorclass=pymysql.cursors.DictCursor
    )

def check_db_connection():
    """Valida conexión a la base de datos."""
    try:
        with get_db() as conn:
            conn.cursor().execute("SELECT 1")
    except Exception as e:
        print(f"Error al conectar DB: {str(e)}")
        exit(1)
    
@contextmanager
def get_db():
    conn = get_connection()
    try:
        yield conn
    finally:
        conn.close()
