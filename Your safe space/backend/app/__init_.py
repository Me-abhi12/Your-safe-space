from flask import Flask
from flask_cors import CORS
from flask_limiter import Limiter  # type: ignore
import flask_limiter.util  # type: ignore

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.config[os.environ.get("FLASK_ENV", "default")]')
    
    # Security middleware
    CORS(app, supports_credentials=True)
    
    limiter = Limiter(
        flask_limiter.util.get_remote_address,
        app=app,
        default_limits=["200 per day", "50 per hour"],
        storage_uri="memory://",
    )
    
    # Register blueprints
    from app.auth import auth_bp # pyright: ignore[reportMissingImports]
    from app.chat import chat_bp # pyright: ignore[reportMissingImports]
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(chat_bp, url_prefix='/api')
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return {'error': 'Resource not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return {'error': 'Internal server error'}, 500
    
    return app