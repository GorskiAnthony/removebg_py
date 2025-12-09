/**
 * Gestionnaire pour le formulaire d'upload et la progression
 */

document.addEventListener('DOMContentLoaded', function() {
    const uploadForm = document.getElementById('uploadForm');
    const fileInput = document.getElementById('images');
    const fileList = document.getElementById('file-list');
    const submitBtn = document.getElementById('submitBtn');
    const progressSection = document.getElementById('progressSection');
    const resultSection = document.getElementById('resultSection');
    const progressFill = document.getElementById('progressFill');
    const progressText = document.getElementById('progressText');
    const progressStatus = document.getElementById('progressStatus');
    const downloadLink = document.getElementById('downloadLink');
    
    let selectedFiles = [];
    
    // Gestionnaire de sélection de fichiers
    fileInput.addEventListener('change', function(e) {
        const files = Array.from(e.target.files);
        selectedFiles = [];
        
        // Validation et ajout des fichiers
        files.forEach(file => {
            const validation = RemoveBGUtils.isValidImageFile(file);
            if (validation.valid) {
                selectedFiles.push(file);
            } else {
                RemoveBGUtils.showError(`${file.name}: ${validation.error}`);
            }
        });
        
        updateFileList();
        updateSubmitButton();
    });
    
    // Drag & Drop
    const fileInputDisplay = document.querySelector('.file-input-display');
    
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        fileInputDisplay.addEventListener(eventName, preventDefaults, false);
    });
    
    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }
    
    ['dragenter', 'dragover'].forEach(eventName => {
        fileInputDisplay.addEventListener(eventName, highlight, false);
    });
    
    ['dragleave', 'drop'].forEach(eventName => {
        fileInputDisplay.addEventListener(eventName, unhighlight, false);
    });
    
    function highlight() {
        fileInputDisplay.classList.add('drag-over');
    }
    
    function unhighlight() {
        fileInputDisplay.classList.remove('drag-over');
    }
    
    fileInputDisplay.addEventListener('drop', handleDrop, false);
    
    function handleDrop(e) {
        const files = Array.from(e.dataTransfer.files);
        selectedFiles = [];
        
        files.forEach(file => {
            const validation = RemoveBGUtils.isValidImageFile(file);
            if (validation.valid) {
                selectedFiles.push(file);
            } else {
                RemoveBGUtils.showError(`${file.name}: ${validation.error}`);
            }
        });
        
        updateFileList();
        updateSubmitButton();
        
        // Mettre à jour l'input file (limitation: ne peut pas définir files programmatiquement)
        if (selectedFiles.length > 0) {
            const fileNames = selectedFiles.map(f => f.name).join(', ');
            document.querySelector('.file-main').textContent = `${selectedFiles.length} fichier(s) sélectionné(s)`;
            document.querySelector('.file-sub').textContent = fileNames.length > 50 ? fileNames.substring(0, 50) + '...' : fileNames;
        }
    }
    
    // Mise à jour de l'affichage des fichiers
    function updateFileList() {
        fileList.innerHTML = '';
        
        selectedFiles.forEach((file, index) => {
            const fileItem = document.createElement('div');
            fileItem.className = 'file-item';
            
            fileItem.innerHTML = `
                <div class="file-item-icon">🖼️</div>
                <div class="file-item-info">
                    <div class="file-item-name">${file.name}</div>
                    <div class="file-item-size">${RemoveBGUtils.formatFileSize(file.size)}</div>
                </div>
                <button type="button" onclick="removeFile(${index})" style="background: none; border: none; color: #dc2626; cursor: pointer; font-size: 1.2rem;">❌</button>
            `;
            
            fileList.appendChild(fileItem);
        });
    }
    
    // Fonction globale pour supprimer un fichier
    window.removeFile = function(index) {
        selectedFiles.splice(index, 1);
        updateFileList();
        updateSubmitButton();
        
        // Réinitialiser le file input si tous les fichiers sont supprimés
        if (selectedFiles.length === 0) {
            fileInput.value = '';
            document.querySelector('.file-main').textContent = 'Cliquez pour sélectionner vos images';
            document.querySelector('.file-sub').textContent = 'ou glissez-déposez ici';
        }
    };
    
    // Mise à jour du bouton de soumission
    function updateSubmitButton() {
        if (selectedFiles.length > 0) {
            submitBtn.disabled = false;
            submitBtn.querySelector('.btn-text').textContent = `Traiter ${selectedFiles.length} image(s)`;
        } else {
            submitBtn.disabled = true;
            submitBtn.querySelector('.btn-text').textContent = 'Supprimer les arrière-plans';
        }
    }
    
    // Gestionnaire de soumission du formulaire
    uploadForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        if (selectedFiles.length === 0) {
            RemoveBGUtils.showError('Veuillez sélectionner au moins une image');
            return;
        }
        
        // Préparer l'interface pour le traitement
        showProgressSection();
        startProgressAnimation();
        
        // Préparer les données du formulaire
        const formData = new FormData();
        const modelSelect = document.getElementById('model');
        formData.append('model', modelSelect.value);
        
        selectedFiles.forEach(file => {
            formData.append('images', file);
        });
        
        // Envoyer la requête
        fetch('/process', {
            method: 'POST',
            body: formData
        })
        .then(handleResponse)
        .then(handleSuccess)
        .catch(handleError);
    });
    
    // Afficher la section de progression
    function showProgressSection() {
        progressSection.style.display = 'block';
        resultSection.style.display = 'none';
        
        submitBtn.disabled = true;
        submitBtn.querySelector('.btn-text').textContent = 'Traitement en cours...';
        
        // Scroll vers la section de progression
        progressSection.scrollIntoView({ behavior: 'smooth' });
    }
    
    // Animation de progression
    function startProgressAnimation() {
        let progress = 0;
        const increment = Math.max(1, Math.floor(85 / selectedFiles.length));
        
        const interval = setInterval(() => {
            progress += increment;
            progress = Math.min(progress, 85); // Max 85% en simulation
            
            updateProgress(progress, `Traitement en cours... ${progress}%`);
            
            if (progress >= 85) {
                clearInterval(interval);
                updateProgress(90, 'Finalisation...');
            }
        }, 1000 + Math.random() * 1000); // Variation réaliste
        
        // Stocker l'intervalle pour pouvoir l'arrêter
        uploadForm.progressInterval = interval;
    }
    
    // Mettre à jour la progression
    function updateProgress(percentage, message) {
        progressFill.style.width = percentage + '%';
        progressText.textContent = percentage + '%';
        progressStatus.textContent = message;
    }
    
    // Gestion de la réponse
    function handleResponse(response) {
        // Arrêter l'animation de progression
        if (uploadForm.progressInterval) {
            clearInterval(uploadForm.progressInterval);
        }
        
        if (!response.ok) {
            return response.text().then(text => {
                throw new Error(text || `Erreur ${response.status}`);
            });
        }
        
        return response.blob();
    }
    
    // Gestion du succès
    function handleSuccess(blob) {
        // Finaliser la progression
        updateProgress(100, '✅ Traitement terminé !');
        
        // Créer le lien de téléchargement
        const url = URL.createObjectURL(blob);
        downloadLink.href = url;
        downloadLink.download = `images_sans_fond_${Date.now()}.zip`;
        
        // Afficher la section de résultat après un délai
        setTimeout(() => {
            progressSection.style.display = 'none';
            resultSection.style.display = 'block';
            resultSection.scrollIntoView({ behavior: 'smooth' });
            
            // Réactiver le formulaire
            resetForm();
            
            RemoveBGUtils.showSuccess(`${selectedFiles.length} image(s) traitée(s) avec succès !`);
        }, 1500);
    }
    
    // Gestion des erreurs
    function handleError(error) {
        // Arrêter l'animation de progression
        if (uploadForm.progressInterval) {
            clearInterval(uploadForm.progressInterval);
        }
        
        console.error('Erreur lors du traitement:', error);
        
        // Cacher la progression et afficher l'erreur
        progressSection.style.display = 'none';
        RemoveBGUtils.showError(`Erreur lors du traitement: ${error.message}`);
        
        // Réactiver le formulaire
        resetForm();
    }
    
    // Réinitialiser le formulaire
    function resetForm() {
        submitBtn.disabled = false;
        submitBtn.querySelector('.btn-text').textContent = selectedFiles.length > 0 ? 
            `Traiter ${selectedFiles.length} image(s)` : 'Supprimer les arrière-plans';
        
        // Réinitialiser la progression
        updateProgress(0, 'Prêt...');
    }
});