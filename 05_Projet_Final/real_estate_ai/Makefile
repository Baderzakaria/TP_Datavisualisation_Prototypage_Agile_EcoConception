# Makefile for SmartPrice AI - TP 5 MLOps Pipeline
# Automates training, testing, deployment, and monitoring

.PHONY: help install train test deploy monitor clean setup

# Default target
help:
	@echo "SmartPrice AI - MLOps Pipeline"
	@echo "=============================="
	@echo ""
	@echo "Available targets:"
	@echo "  setup     - Install dependencies and setup environment"
	@echo "  train     - Train the model with world real estate data"
	@echo "  test      - Run comprehensive test suite"
	@echo "  deploy    - Deploy model to production"
	@echo "  monitor   - Monitor model performance and data drift"
	@echo "  retrain   - Schedule automatic retraining"
	@echo "  clean     - Clean temporary files and models"
	@echo "  benchmark - Run performance benchmarks"
	@echo "  docs      - Generate documentation"
	@echo "  lint      - Run code linting"
	@echo "  format    - Format code with black"
	@echo ""

# Setup environment
setup:
	@echo "Setting up SmartPrice AI environment..."
	pip install -r requirements.txt
	pip install -r requirements-dev.txt
	mkdir -p models data logs
	@echo "Environment setup complete!"

# Install dependencies
install:
	@echo "Installing dependencies..."
	pip install -r requirements.txt

# Train model
train:
	@echo "Training SmartPrice AI model..."
	cd models && python train.py
	@echo "Training completed!"

# Run tests
test:
	@echo "Running test suite..."
	cd tests && python test_suite.py
	@echo "Tests completed!"

# Run specific test categories
test-unit:
	@echo "Running unit tests..."
	cd tests && python -m unittest test_suite.TestSmartPriceAI -v

test-integration:
	@echo "Running integration tests..."
	cd tests && python -m unittest test_suite.TestMLOpsPipeline -v

test-performance:
	@echo "Running performance tests..."
	cd tests && python -m unittest test_suite.TestPerformanceTests -v

# Deploy model
deploy:
	@echo "Deploying model to production..."
	cd mlops && python pipeline.py --mode run
	@echo "Deployment completed!"

# Monitor model
monitor:
	@echo "Monitoring model performance..."
	cd mlops && python pipeline.py --mode monitor

# Schedule retraining
retrain:
	@echo "Scheduling automatic retraining..."
	cd mlops && python pipeline.py --mode schedule

# Run MLOps pipeline
pipeline:
	@echo "Running complete MLOps pipeline..."
	cd mlops && python pipeline.py --mode run

# Performance benchmark
benchmark:
	@echo "Running performance benchmark..."
	cd tests && python -c "from test_suite import run_performance_benchmark; run_performance_benchmark()"

# Generate documentation
docs:
	@echo "Generating documentation..."
	pdoc --html --output-dir docs smartprice_ai
	@echo "Documentation generated in docs/"

# Code linting
lint:
	@echo "Running code linting..."
	flake8 technical_implementation/ mlops/ tests/
	pylint technical_implementation/smartprice_ai.py
	@echo "Linting completed!"

# Code formatting
format:
	@echo "Formatting code..."
	black technical_implementation/ mlops/ tests/
	isort technical_implementation/ mlops/ tests/
	@echo "Code formatting completed!"

# Clean temporary files
clean:
	@echo "Cleaning temporary files..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type f -name "*.log" -delete
	find . -type f -name "*.tmp" -delete
	rm -rf models/*.pkl models/*.json
	rm -rf logs/*
	@echo "Cleanup completed!"

# Full pipeline (train + test + deploy)
full-pipeline: train test deploy
	@echo "Full pipeline completed successfully!"

# Development workflow
dev-setup: setup
	@echo "Development environment ready!"
	@echo "Run 'make train' to train the model"
	@echo "Run 'make test' to run tests"
	@echo "Run 'make deploy' to deploy"

# Production deployment
prod-deploy: test deploy monitor
	@echo "Production deployment completed!"

# Data validation
validate-data:
	@echo "Validating data quality..."
	python -c "import pandas as pd; df = pd.read_csv('data/world_real_estate_data(147k).csv'); print(f'Data shape: {df.shape}'); print(f'Missing values: {df.isnull().sum().sum()}'); print(f'Price range: ${df[\"price_in_USD\"].min():,.0f} - ${df[\"price_in_USD\"].max():,.0f}')"

# Model evaluation
evaluate:
	@echo "Evaluating model performance..."
	cd models && python -c "from train import train_model; ai, results = train_model(); print(f'R² Score: {results[\"r2\"]:.3f}'); print(f'MAE: {results[\"mae\"]:,.0f}'); print(f'Relative Error: {results[\"relative_error\"]:.1f}%')"

# Security scan
security-scan:
	@echo "Running security scan..."
	safety check
	bandit -r technical_implementation/ mlops/ tests/
	@echo "Security scan completed!"

# Coverage report
coverage:
	@echo "Generating coverage report..."
	coverage run -m pytest tests/
	coverage report
	coverage html
	@echo "Coverage report generated!"

# Docker operations
docker-build:
	@echo "Building Docker image..."
	docker build -t smartprice-ai .

docker-run:
	@echo "Running Docker container..."
	docker run -p 8000:8000 smartprice-ai

# Kubernetes deployment
k8s-deploy:
	@echo "Deploying to Kubernetes..."
	kubectl apply -f k8s/
	@echo "Kubernetes deployment completed!"

# Backup models
backup-models:
	@echo "Backing up models..."
	tar -czf models_backup_$(shell date +%Y%m%d_%H%M%S).tar.gz models/
	@echo "Models backed up!"

# Restore models
restore-models:
	@echo "Restoring models from backup..."
	tar -xzf models_backup_*.tar.gz
	@echo "Models restored!"

# Health check
health-check:
	@echo "Performing health check..."
	curl -f http://localhost:8000/health || echo "Service not running"
	@echo "Health check completed!"

# Status report
status:
	@echo "SmartPrice AI Status Report"
	@echo "=========================="
	@echo "Model files:"
	@ls -la models/ 2>/dev/null || echo "No models found"
	@echo ""
	@echo "Log files:"
	@ls -la logs/ 2>/dev/null || echo "No logs found"
	@echo ""
	@echo "Data files:"
	@ls -la data/ 2>/dev/null || echo "No data files found"

# Quick start for new users
quickstart: setup train test
	@echo "Quick start completed!"
	@echo "Model trained and tested successfully!"
	@echo "Run 'make deploy' to deploy to production"

# Complete workflow
all: setup train test deploy monitor
	@echo "Complete workflow finished successfully!"

# Help for specific targets
help-train:
	@echo "Train target:"
	@echo "  - Loads world real estate data"
	@echo "  - Preprocesses data automatically"
	@echo "  - Trains model with cross-validation"
	@echo "  - Saves model and metadata"

help-test:
	@echo "Test target:"
	@echo "  - Runs unit tests"
	@echo "  - Runs integration tests"
	@echo "  - Runs performance tests"
	@echo "  - Generates coverage report"

help-deploy:
	@echo "Deploy target:"
	@echo "  - Validates model performance"
	@echo "  - Deploys to production"
	@echo "  - Sets up monitoring"
	@echo "  - Sends notifications"

# Version information
version:
	@echo "SmartPrice AI v1.0.0"
	@echo "TP 5 - MLOps Pipeline"
	@echo "Built with Python $(shell python --version)"