# Makefile simplifié

.PHONY: help install train test predict clean

help: ## Aide
	@echo "Commandes disponibles:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## Installer les dépendances
	pip install -r requirements.txt

train: ## Entraîner le modèle
	python scripts/train.py

test: ## Exécuter les tests unitaires
	pytest test_spam_detector.py -v

test-performance: ## Exécuter les tests de performance
	pytest test_performance.py -v

test-all: ## Exécuter tous les tests
	pytest test_spam_detector.py test_performance.py -v

predict: ## Faire des prédictions
	python scripts/predict.py

dashboard: ## Lancer le dashboard Streamlit
	streamlit run dashboard/app.py

dashboard-build: train ## Construire et tester le dashboard
	@echo "Building dashboard..."
	streamlit run dashboard/app.py --server.headless true --server.port 8501 &
	@echo "Dashboard disponible sur http://localhost:8501"

clean: ## Nettoyer
	rm -rf __pycache__/
	rm -rf *.pyc
	rm -rf .pytest_cache/

# TP 4 - Quality Assurance Commands
api: ## Lancer l'API Flask
	python scripts/api.py

test-api: ## Tester l'API avec email spam
	curl -X POST http://localhost:5000/predict \
		-H "Content-Type: application/json" \
		-d '{"text": "Free money! Click here now!"}'

test-api-ham: ## Tester l'API avec email ham
	curl -X POST http://localhost:5000/predict \
		-H "Content-Type: application/json" \
		-d '{"text": "Meeting tomorrow at 3pm"}'

test-api-health: ## Tester l'endpoint health de l'API
	curl http://localhost:5000/health

test-api-python: ## Tester l'API avec script Python
	python test_api.py

qa-all: install train test-all dashboard-build api ## Pipeline QA complet TP 4