"""
Point d'entrée principal de l'application Flask.
Lance le serveur de développement.
"""

from app import create_app
import os

if __name__ == '__main__':
    app = create_app()
    
    # Configuration pour le développement
    debug_mode = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '127.0.0.1')
    
    print(f"🚀 Démarrage de l'application RemoveBG...")
    print(f"📍 URL: http://{host}:{port}")
    print(f"🔧 Mode debug: {debug_mode}")
    
    app.run(
        host=host,
        port=port,
        debug=debug_mode
    )