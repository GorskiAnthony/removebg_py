/**
 * Fonctions utilitaires pour l'application RemoveBG
 */

// Utilitaires pour la taille des fichiers
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

// Validation des fichiers
function isValidImageFile(file) {
    const validTypes = ['image/jpeg', 'image/jpg', 'image/png', 'image/gif', 'image/webp'];
    const maxSize = 10 * 1024 * 1024; // 10MB
    
    if (!validTypes.includes(file.type)) {
        return { valid: false, error: 'Type de fichier non supporté' };
    }
    
    if (file.size > maxSize) {
        return { valid: false, error: 'Fichier trop volumineux (max 10MB)' };
    }
    
    return { valid: true };
}

// Gestionnaire d'erreurs global
function showError(message) {
    alert('❌ ' + message);
    console.error('Erreur:', message);
}

function showSuccess(message) {
    console.log('✅ ' + message);
}

// Export pour utilisation dans d'autres modules
window.RemoveBGUtils = {
    formatFileSize,
    isValidImageFile,
    showError,
    showSuccess
};