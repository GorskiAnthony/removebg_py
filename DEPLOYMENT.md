# 🚀 Guide de Déploiement Docker & Production

## 🏗️ Ce qui a été créé

### 📦 Docker
- **`Dockerfile`** : Image de production optimisée
- **`docker-compose.yml`** : Orchestration des services
- **`nginx/nginx.conf`** : Proxy reverse avec SSL ready

### 🔧 Scripts d'automatisation
- **`deploy.sh`** : Script de déploiement automatique
- **`Makefile`** : Commandes rapides (`make run`, `make deploy`, etc.)
- **`.env.example`** : Template de configuration

### ☁️ CI/CD & Cloud
- **`.github/workflows/deploy.yml`** : Pipeline GitHub Actions
- **`k8s/deployment.yml`** : Configuration Kubernetes

## 🚀 Déploiement Quick Start

### Option 1: Docker Compose (Recommandé)
```bash
# 1. Cloner et configurer
git clone <your-repo>
cd remove_bg
cp .env.example .env
# Éditer .env avec vos valeurs

# 2. Lancer avec le script automatique
./deploy.sh

# OU manuellement
make build
make run
```

### Option 2: Docker simple
```bash
# Construire l'image
docker build -t removebg .

# Lancer le conteneur
docker run -d -p 8000:8000 \
  -e SECRET_KEY=your-secret \
  -e FLASK_ENV=production \
  removebg
```

### Option 3: Production avec Nginx
```bash
# Lancer avec nginx (proxy reverse)
docker-compose --profile production up -d
```

## 🌐 URLs d'accès

- **Application directe**: http://localhost:8000
- **Avec Nginx**: http://localhost:80
- **Health check**: http://localhost:8000/

## 📊 Monitoring & Logs

```bash
# Voir les logs
make logs
# ou
docker-compose logs -f

# Status des conteneurs
make status

# Shell dans le conteneur
make shell
```

## 🔧 Commandes utiles

```bash
# Développement local
make dev                 # Lancer en mode dev
make install            # Installer dépendances

# Docker
make build              # Construire l'image
make run                # Lancer les conteneurs
make stop               # Arrêter
make restart            # Redémarrer
make clean              # Nettoyer tout

# Production
make deploy             # Déploiement complet
make status             # Vérifier le statut
```

## ☁️ Déploiement Cloud

### GitHub Actions (Automatique)
1. Push sur `main` → Build automatique
2. Image publiée sur GitHub Container Registry
3. Déploiement automatique (à configurer)

### Kubernetes
```bash
kubectl apply -f k8s/deployment.yml
```

### Docker Swarm
```bash
docker stack deploy -c docker-compose.yml removebg
```

## 🔒 Production Checklist

- [ ] Configurer `SECRET_KEY` sécurisée
- [ ] Activer HTTPS dans nginx
- [ ] Configurer monitoring (logs, métriques)
- [ ] Backup des données si nécessaire
- [ ] Mise à jour des certificats SSL
- [ ] Surveillance des ressources (CPU, RAM)

## ⚡ Performance

**Configuration optimisée pour :**
- **CPU**: 1 core, burst à 2 cores
- **RAM**: 1-2GB recommandés
- **Workers**: 4 processus Gunicorn
- **Upload**: Max 100MB total, 10MB par fichier

## 🚨 Dépannage

```bash
# Logs d'erreurs
docker-compose logs removebg

# Redémarrer un service
docker-compose restart removebg

# Shell debug
docker-compose exec removebg /bin/bash

# Test de connectivité
curl -v http://localhost:8000/
```

## 🔄 Mise à jour

```bash
# Nouvelle version
git pull
make build
make restart
```

---

**🎉 Votre application RemoveBG est maintenant prête pour la production !**