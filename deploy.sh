#!/bin/bash
set -e

echo "🚀 Déploiement de RemoveBG en production"
echo "======================================="

# Couleurs pour les messages
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Vérifications préalables
echo -e "${YELLOW}📋 Vérifications préalables...${NC}"

if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker n'est pas installé${NC}"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}❌ Docker Compose n'est pas installé${NC}"
    exit 1
fi

# Vérifier que le fichier .env existe
if [ ! -f .env ]; then
    echo -e "${YELLOW}⚠️  Fichier .env manquant, copie de .env.example${NC}"
    cp .env.example .env
    echo -e "${RED}❌ Veuillez configurer le fichier .env avant de continuer${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Vérifications OK${NC}"

# Arrêt des conteneurs existants
echo -e "${YELLOW}🛑 Arrêt des conteneurs existants...${NC}"
docker-compose down || true

# Construction de l'image
echo -e "${YELLOW}🏗️  Construction de l'image Docker...${NC}"
docker-compose build --no-cache

# Démarrage des services
echo -e "${YELLOW}🚀 Démarrage des services...${NC}"
docker-compose up -d

# Attendre que les services soient prêts
echo -e "${YELLOW}⏳ Attente du démarrage des services...${NC}"
sleep 10

# Test de santé
echo -e "${YELLOW}🏥 Test de santé...${NC}"
if curl -f http://localhost:8000/ > /dev/null 2>&1; then
    echo -e "${GREEN}✅ Application déployée avec succès !${NC}"
    echo -e "${GREEN}🌐 URL: http://localhost:8000${NC}"
else
    echo -e "${RED}❌ Échec du test de santé${NC}"
    echo -e "${YELLOW}📝 Logs de l'application:${NC}"
    docker-compose logs removebg
    exit 1
fi

# Afficher les logs en temps réel (optionnel)
read -p "Voulez-vous voir les logs en temps réel ? (y/N) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    docker-compose logs -f
fi