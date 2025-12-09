"""
Routes principales de l'application Flask.
Gère les endpoints pour l'interface utilisateur et le traitement des images.
"""

from flask import Blueprint, render_template, request, send_file, flash, jsonify
from werkzeug.datastructures import FileStorage
from app.services.background_removal import BackgroundRemovalService
from app.services.zip_service import ZipService
from typing import List, Tuple
import os

main = Blueprint('main', __name__)

# Services
bg_service = BackgroundRemovalService()
zip_service = ZipService()

@main.route('/')
def index():
    """Page d'accueil avec le formulaire de téléchargement."""
    return render_template('index.html', models=bg_service.MODELS)

@main.route('/about')
def about():
    """Page À propos."""
    return render_template('about.html')

@main.route('/help')
def help():
    """Page d'aide."""
    return render_template('help.html')

@main.route('/process', methods=['POST'])
def process_images():
    """
    Traite les images téléchargées et retourne un ZIP.
    """
    try:
        # Récupération des données
        files = request.files.getlist('images')
        model_choice = request.form.get('model', 'auto')
        
        if not files or all(f.filename == '' for f in files):
            return "Aucun fichier sélectionné", 400
        
        # Validation et traitement
        processed_images: List[Tuple[str, bytes]] = []
        errors: List[str] = []
        
        for file in files:
            if file.filename == '':
                continue
            
            try:
                # Lire les données
                image_data = file.read()
                
                # Validation
                is_valid, error_msg = bg_service.validate_image(image_data)
                if not is_valid:
                    errors.append(f"{file.filename}: {error_msg}")
                    continue
                
                # Déterminer le modèle
                if model_choice == 'auto':
                    selected_model = bg_service.detect_best_model(image_data)
                    print(f"Modèle automatique pour {file.filename}: {selected_model}")
                else:
                    selected_model = model_choice
                
                # Traitement
                print(f"Traitement de {file.filename} avec {selected_model}...")
                processed_data = bg_service.process_image(image_data, selected_model)
                
                # Vérifier le résultat
                if len(processed_data) < 1000:
                    errors.append(f"{file.filename}: Résultat de traitement trop petit")
                    continue
                
                # Nom de fichier de sortie
                output_name = bg_service.generate_output_filename(file.filename)
                processed_images.append((output_name, processed_data))
                
                print(f"✅ {file.filename} traité avec succès")
                
            except Exception as e:
                error_msg = f"{file.filename}: {str(e)}"
                errors.append(error_msg)
                print(f"❌ Erreur: {error_msg}")
        
        # Vérifier qu'au moins une image a été traitée
        if not processed_images:
            error_summary = "Aucune image n'a pu être traitée."
            if errors:
                error_summary += f" Erreurs: {'; '.join(errors[:3])}"
            return error_summary, 400
        
        # Créer le ZIP
        zip_buffer = zip_service.create_zip_from_processed_images(processed_images)
        download_name = zip_service.get_download_filename(len(processed_images))
        
        print(f"ZIP créé avec {len(processed_images)} images")
        if errors:
            print(f"Erreurs ignorées: {errors}")
        
        return send_file(
            zip_buffer,
            mimetype='application/zip',
            as_attachment=True,
            download_name=download_name
        )
        
    except Exception as e:
        print(f"Erreur générale: {e}")
        return f"Erreur du serveur: {str(e)}", 500

@main.route('/api/models')
def api_models():
    """API pour récupérer la liste des modèles disponibles."""
    return jsonify({
        'models': [
            {'id': 'auto', 'name': 'Automatique (recommandé)', 'icon': '🤖'},
            *[{'id': k, 'name': v, 'icon': '🎯'} for k, v in bg_service.MODELS.items()]
        ]
    })

@main.errorhandler(413)
def too_large(e):
    """Gestionnaire d'erreur pour les fichiers trop volumineux."""
    return "Fichier(s) trop volumineux. Maximum autorisé: 50MB au total.", 413

@main.errorhandler(500)
def server_error(e):
    """Gestionnaire d'erreur serveur."""
    return render_template('error.html', 
                         title="Erreur serveur",
                         message="Une erreur inattendue s'est produite."), 500