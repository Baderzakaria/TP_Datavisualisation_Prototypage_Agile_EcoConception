#!/bin/bash
# Script de setup Git et DVC

echo "🚀 Setup MLOps Project"

# Initialiser Git si pas déjà fait
if [ ! -d ".git" ]; then
    echo "📁 Initialisation Git..."
    git init
    echo "data/" >> .gitignore
    echo "models/" >> .gitignore
    echo "__pycache__/" >> .gitignore
    echo "*.pyc" >> .gitignore
    git add .
    git commit -m "Initial commit: MLOps spam detector"
fi

# Initialiser DVC si pas déjà fait
if [ ! -d ".dvc" ]; then
    echo "📊 Initialisation DVC..."
    dvc init
    dvc add data/spam_ham_dataset.csv
    git add .dvc data/spam_ham_dataset.csv.dvc
    git commit -m "Add dataset with DVC"
fi

echo "✅ Setup terminé!"
echo ""
echo "Commandes disponibles:"
echo "  make install  - Installer les dépendances"
echo "  make train    - Entraîner le modèle"
echo "  make test     - Exécuter les tests"
echo "  make predict  - Faire des prédictions"
echo "  make evaluate - Évaluer le modèle"
