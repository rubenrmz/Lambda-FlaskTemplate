# src/api/routes/routes.py
import time, logging
from flask import Blueprint, jsonify
from src.config.extensions import get_connection
from src.middleware.key_auth import require_admin_key

logger = logging.getLogger(__name__)

health_bp = Blueprint('health', __name__)

@health_bp.route('/health', methods=['GET'])
@require_admin_key
def health_check():
    """
    Endpoint para verificar el estado del servicio
    """
    return jsonify({
        'success': True,
        'status': 'healthy',
        'service': 'App Healthcheck',
        'version': '1.0'
    }), 200

@health_bp.route('/health/db', methods=['GET'])
@require_admin_key
def database_health():
    """Healthcheck de base de datos"""
    try:
        start = time.time()
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT VERSION()')
            version = cursor.fetchone()
            cursor.close()
        query_time = (time.time() - start) * 1000
        
        return jsonify({
            'success': True,
            'response_time_ms': round(query_time, 2),
            'version': version['VERSION()']
        }), 200
    except Exception as e:
        logger.error('[healthcheck]: %s', str(e))
        return jsonify({
            'success': False,
            'error': 'Ha ocurrido un error.'
        }), 503


@health_bp.route('/health/db/data', methods=['GET'])
@require_admin_key
def database_health_table():
    """Healthcheck con datos de tabla"""
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM situacion_certificacion')
            results = cursor.fetchall()
            cursor.close()
        
        return jsonify({
            'success': True,
            'data': results
        }), 200
    except Exception as e:
        logger.error('[healthcheck]: %s', str(e))
        return jsonify({
            'success': False,
            'error': 'Ha ocurrido un error.'
        }), 503
