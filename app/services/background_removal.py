"""
Service pour la suppression d'arrière-plan des images.
Gère la détection automatique des modèles et le traitement des images.
"""

from rembg import remove, new_session
from PIL import Image
import numpy as np
import io
import os
from typing import Tuple, Optional

class BackgroundRemovalService:
    """Service principal pour la suppression d'arrière-plan."""
    
    MODELS = {
        'u2net': 'Modèle général (par défaut)',
        'u2netp': 'Version plus rapide',
        'u2net_human_seg': 'Spécialisé pour les personnes',
        'silueta': 'Portraits et objets',
        'isnet-general-use': 'Haute qualité'
    }
    
    def __init__(self):
        """Initialise le service."""
        pass
    
    def detect_best_model(self, image_bytes: bytes) -> str:
        """
        Détecte automatiquement le meilleur modèle basé sur le contenu de l'image.
        
        Args:
            image_bytes: Données binaires de l'image
            
        Returns:
            Nom du modèle recommandé
        """
        try:
            image = Image.open(io.BytesIO(image_bytes))
            img_array = np.array(image)
            height, width = img_array.shape[:2]
            aspect_ratio = width / height
            
            # Logique de détection
            if aspect_ratio > 0.6 and aspect_ratio < 1.4 and height > 400:
                # Probablement un portrait
                return "u2net_human_seg"
            elif width > 800 or height > 600:
                # Grande image, utiliser haute qualité
                return "isnet-general-use"
            else:
                # Image standard
                return "u2net"
                
        except Exception as e:
            print(f"Erreur dans la détection automatique: {e}")
            return "u2net"  # Fallback
    
    def process_image(self, image_bytes: bytes, model_name: str) -> bytes:
        """
        Traite une image avec le modèle spécifié.
        
        Args:
            image_bytes: Données binaires de l'image
            model_name: Nom du modèle à utiliser
            
        Returns:
            Données binaires de l'image traitée
            
        Raises:
            Exception: En cas d'erreur de traitement
        """
        try:
            if model_name == "u2net":
                # Modèle par défaut
                return remove(image_bytes)
            else:
                # Utiliser une session avec modèle spécifique
                session = new_session(model_name)
                return remove(image_bytes, session=session)
                
        except Exception as e:
            print(f"Erreur avec le modèle {model_name}: {e}")
            # Fallback sur le modèle par défaut
            try:
                return remove(image_bytes)
            except Exception as fallback_error:
                raise Exception(f"Échec du traitement même avec le modèle par défaut: {fallback_error}")
    
    def validate_image(self, image_bytes: bytes) -> Tuple[bool, Optional[str]]:
        """
        Valide qu'un fichier est une image valide.
        
        Args:
            image_bytes: Données binaires à valider
            
        Returns:
            Tuple (is_valid, error_message)
        """
        try:
            image = Image.open(io.BytesIO(image_bytes))
            image.verify()  # Vérification de l'intégrité
            
            # Vérifications supplémentaires
            if len(image_bytes) > 10 * 1024 * 1024:  # 10MB max par image
                return False, "Image trop volumineuse (max 10MB)"
            
            return True, None
            
        except Exception as e:
            return False, f"Fichier image invalide: {str(e)}"
    
    def generate_output_filename(self, original_filename: str) -> str:
        """
        Génère un nom de fichier de sortie propre.
        
        Args:
            original_filename: Nom du fichier original
            
        Returns:
            Nom de fichier de sortie avec extension PNG
        """
        base_name, _ = os.path.splitext(original_filename)
        # Nettoyer le nom de fichier
        clean_name = "".join(c for c in base_name if c.isalnum() or c in (' ', '-', '_')).strip()
        return f"{clean_name}_no_bg.png"