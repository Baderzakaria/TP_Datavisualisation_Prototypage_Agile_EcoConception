# Makefile TP 4 - Quality Assurance

.PHONY: help install api test-api test-api-ham test-api-health test-api-python clean

help: ## Aide TP 4
	@echo "Commandes TP 4 - Quality Assurance:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Installer les dépendances TP 4
	pip install -r requirements.txt

api: ## Lancer l'API Flask
	python api_analysis/spam_api.py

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
	python api_analysis/test_api.py

test-all: test-api-python test-api test-api-ham test-api-health ## Exécuter tous les tests

clean: ## Nettoyer
	rm -rf __pycache__/
	rm -rf *.pyc
	rm -rf .pytest_cache/

qa-complete: install api test-all ## Pipeline QA complet TP 4
