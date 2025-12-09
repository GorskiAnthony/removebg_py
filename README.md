# RemoveBG - Suppression d'arrière-plan intelligente

Application web Flask pour la suppression automatique d'arrière-plan d'images utilisant l'intelligence artificielle.

## ✨ Fonctionnalités

- 🤖 **Détection automatique** du meilleur modèle IA pour chaque image
- 🎯 **4 modèles spécialisés** : général, personnes, haute qualité, rapide
- 📱 **Interface moderne** et responsive
- ⚡ **Traitement batch** de plusieurs images simultanément
- 📦 **Téléchargement ZIP** automatique
- 🔒 **Confidentialité** - aucune donnée stockée
- 📊 **Barre de progression** en temps réel

## 🚀 Installation

### Prérequis
- Python 3.8+
- pip

### Installation rapide
```bash
# Cloner le projet
git clone <url-du-repo>
cd remove_bg

# Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate  # Sur Windows: .venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Lancer l'application
python run.py
```

L'application sera accessible sur `http://127.0.0.1:5000`

## 🏗️ Architecture

```
remove_bg/
├── app/                     # Application principale
│   ├── __init__.py         # Factory Flask
│   ├── routes.py           # Routes et endpoints
│   ├── services/           # Services métier
│   │   ├── background_removal.py
│   │   └── zip_service.py
│   ├── templates/          # Templates Jinja2
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── help.html
│   │   ├── about.html
│   │   └── error.html
│   └── static/             # Fichiers statiques
│       ├── css/
│       │   └── style.css
│       └── js/
│           ├── main.js
│           └── upload.js
├── config.py               # Configuration
├── requirements.txt        # Dépendances
├── run.py                 # Point d'entrée
└── README.md              # Documentation
```

## 🎯 Modèles IA disponibles

| Modèle | Description | Usage recommandé |
|--------|-------------|------------------|
| **Automatique** | Sélection intelligente | Recommandé pour tous |
| **U2Net** | Modèle général équilibré | Images standard |
| **U2Net Human Seg** | Spécialisé personnes | Portraits, selfies |
| **ISNet General** | Haute qualité | Images complexes |
| **Silueta** | Contours précis | Portraits et objets |

## 📋 Formats supportés

- **Entrée** : JPG, PNG, GIF, WebP
- **Sortie** : PNG avec transparence
- **Limite** : 10MB par image, 50MB total

## 🛠️ Configuration

### Variables d'environnement

```bash
# Développement
export FLASK_DEBUG=True
export SECRET_KEY=your-secret-key

# Production
export FLASK_DEBUG=False
export HOST=0.0.0.0
export PORT=8000
```

### Configuration avancée

Modifiez `config.py` pour personnaliser :
- Tailles de fichiers max
- Modèles disponibles
- Paramètres de sécurité

## 🚀 Déploiement

### Développement
```bash
python run.py
```

### Production avec Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 "app:create_app()"
```

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app:create_app()"]
```

## 📊 API

### Endpoints disponibles

- `GET /` - Interface principale
- `POST /process` - Traitement des images
- `GET /help` - Page d'aide
- `GET /about` - À propos
- `GET /api/models` - Liste des modèles (JSON)

### Exemple d'utilisation API

```javascript
const formData = new FormData();
formData.append('model', 'auto');
formData.append('images', fileInput.files[0]);

fetch('/process', {
    method: 'POST',
    body: formData
})
.then(response => response.blob())
.then(blob => {
    // Télécharger le ZIP
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'images_sans_fond.zip';
    a.click();
});
```

## 🔧 Développement

### Structure du code

- **Services** : Logique métier séparée
- **Routes** : Endpoints Flask propres
- **Templates** : Interface utilisateur modulaire
- **Static** : Assets optimisés

### Ajouter un nouveau modèle

1. Modifier `BackgroundRemovalService.MODELS`
2. Mettre à jour la logique de détection automatique
3. Tester avec différents types d'images

### Tests

```bash
# Lancer les tests (quand disponibles)
python -m pytest tests/
```

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Commit (`git commit -am 'Ajouter nouvelle fonctionnalité'`)
4. Push (`git push origin feature/nouvelle-fonctionnalite`)
5. Créer une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 🙏 Remerciements

- [rembg](https://github.com/danielgatis/rembg) - Bibliothèque de suppression d'arrière-plan
- [U2Net](https://github.com/xuebinqin/U-2-Net) - Modèle de segmentation
- [ISNet](https://github.com/xuebinqin/DIS) - Modèle haute précision

---

⭐ **Star ce repo si vous le trouvez utile !**