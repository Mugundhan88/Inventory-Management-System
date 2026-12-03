from flask import Flask

def create_app():
    # Create and configure the Flask application.
    app = Flask(__name__)

    from app.routes import inventory_bp
    app.register_blueprint(inventory_bp)
    return app
