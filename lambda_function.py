# lambda_function.py
from apig_wsgi import make_lambda_handler

app = None
handler = None

def lambda_handler(event, context):
    global app, handler
    
    if handler is None:
        from src import create_app
        app = create_app()
        handler = make_lambda_handler(app)
    
    return handler(event, context)