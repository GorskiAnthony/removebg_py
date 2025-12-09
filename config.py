# Configuration pour différents environnements

import os
from pathlib import Path

class Config:
    """Configuration de base."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB max upload
    
    # Modèles disponibles
    AVAILABLE_MODELS = {
        'u2net': 'Modèle général (par défaut)',
        'u2netp': 'Version plus rapide',
        'u2net_human_seg': 'Spécialisé pour les personnes',
        'silueta': 'Portraits et objets',
        'isnet-general-use': 'Haute qualité'
    }
    
    # Limites de fichiers
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB par fichier
    ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif', 'webp'}
    
class DevelopmentConfig(Config):
    """Configuration pour le développement."""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Configuration pour la production."""
    DEBUG = False
    TESTING = False

class TestingConfig(Config):
    """Configuration pour les tests."""
    DEBUG = True
    TESTING = True
    WTF_CSRF_ENABLED = False

# Mapping des configurations
config_mapping = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}