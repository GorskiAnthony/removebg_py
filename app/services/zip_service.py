"""
Service pour la gestion des fichiers ZIP.
Crée et gère les archives ZIP contenant les images traitées.
"""

import zipfile
import io
from typing import List, Tuple
from werkzeug.datastructures import FileStorage

class ZipService:
    """Service pour la création d'archives ZIP."""
    
    def __init__(self):
        """Initialise le service ZIP."""
        pass
    
    def create_zip_from_processed_images(self, processed_images: List[Tuple[str, bytes]]) -> io.BytesIO:
        """
        Crée un fichier ZIP à partir d'images traitées.
        
        Args:
            processed_images: Liste de tuples (nom_fichier, données_binaires)
            
        Returns:
            Buffer contenant le ZIP
        """
        zip_buffer = io.BytesIO()
        
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            for filename, image_data in processed_images:
                zip_file.writestr(filename, image_data)
        
        zip_buffer.seek(0)
        return zip_buffer
    
    def get_download_filename(self, count: int) -> str:
        """
        Génère un nom de fichier pour le téléchargement.
        
        Args:
            count: Nombre d'images dans l'archive
            
        Returns:
            Nom de fichier pour le téléchargement
        """
        if count == 1:
            return "image_sans_fond.zip"
        else:
            return f"{count}_images_sans_fond.zip"