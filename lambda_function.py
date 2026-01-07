# lambda_function.py
import awsgi

app = None

def lambda_handler(event, context):
    global app
    if app is None:
        from src import create_app
        app = create_app()
    return awsgi.response(app, event, context)
