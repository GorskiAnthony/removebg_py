# Makefile pour RemoveBG
.PHONY: help dev build run stop clean deploy logs test

# Variables
COMPOSE_FILE = docker-compose.yml
SERVICE_NAME = removebg

help: ## Afficher cette aide
	@echo "Commandes disponibles pour RemoveBG:"
	@echo "===================================="
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

dev: ## Lancer en mode développement
	python run.py

install: ## Installer les dépendances
	pip install -r requirements.txt

build: ## Construire l'image Docker
	docker-compose build

run: build ## Lancer avec Docker
	docker-compose up -d
	@echo "✅ Application lancée sur http://localhost:8000"

stop: ## Arrêter les conteneurs
	docker-compose down

clean: ## Nettoyer les conteneurs et images
	docker-compose down --rmi all --volumes --remove-orphans
	docker system prune -f

deploy: ## Déployer en production
	@echo "🚀 Déploiement en production..."
	./deploy.sh

logs: ## Voir les logs
	docker-compose logs -f $(SERVICE_NAME)

test: ## Tester l'application
	python -c "from app import create_app; app = create_app(); print('✅ App OK')"
	@echo "✅ Tests basiques réussis"

status: ## Vérifier le statut
	docker-compose ps
	@echo ""
	@echo "Health check:"
	@curl -s -o /dev/null -w "Status: %{http_code}\n" http://localhost:8000/ || echo "❌ Service indisponible"

restart: stop run ## Redémarrer l'application

shell: ## Ouvrir un shell dans le conteneur
	docker-compose exec $(SERVICE_NAME) /bin/bash

# Raccourcis
up: run
down: stop