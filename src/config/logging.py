# src/config/logging.py
import logging
from src.config import Config

def setup_logging(app):
    """Configura logging para Flask"""
    log_level = getattr(logging, Config.LOG_LEVEL.upper(), logging.INFO)
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)
    root_logger.handlers.clear()

    if Config.FLASK_ENV == 'production':
        formatter = logging.Formatter('%(levelname)s - %(name)s - %(message)s')
    else:
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)
