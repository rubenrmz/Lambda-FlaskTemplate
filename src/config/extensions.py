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

@contextmanager
def get_db():
    conn = get_connection()
    try:
        yield conn
    finally:
        conn.close()
