# Flask Lambda Template

Boilerplate de Flask listo para AWS Lambda con API Gateway.

## Estructura
```
src/
├── api/            # Blueprints y rutas
├── config/         # Configuración y extensiones
├── middleware/     # Autenticación y decoradores
├── models/         # Modelos de base de datos
├── services/       # Lógica de negocio
└── utils/          # Utilidades
```

## Instalación
```bash
pip install -r requirements.txt
cp .env.example .env
```

## Uso local
```bash
python run.py
```

## Deploy Lambda

El archivo `lambda_function.py` es el entry point para AWS Lambda con API Gateway (proxy integration).

Las variables de entorno se configuran en la consola de Lambda o en el template SAM/Serverless.

## Extensiones opcionales

Habilita en variables de entorno:

- `DB_ENABLED` - Flask-SQLAlchemy
- `MA_ENABLED` - Flask-Marshmallow
- `MAIL_ENABLED` - Flask-Mailman
- `REDIS_ENABLED` - Redis

## Licencia

MIT