"""
Application Flask pour la suppression d'arrière-plan d'images.
Architecture propre et maintenable.
"""

from flask import Flask
from app.routes import main
import os

def create_app():
    """Factory pour créer l'application Flask."""
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max par upload
    
    # Enregistrer les blueprints
    app.register_blueprint(main)
    
    return app