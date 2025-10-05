# TP - MLOps Setup (Complete)

## Objectif
Créer un projet spam-detector complet avec Git, DVC, Logistic Regression, et Dashboard Streamlit éco-conçu.

## Checklist
- [x] Initialiser Git et DVC
- [x] Créer train.py et Makefile
- [x] Ajouter tests unitaires et de performance
- [x] Dashboard Streamlit éco-conçu
- [ ] Bonus : GitHub Actions CI/CD

## Structure complète
```
03_Agilite_IA_MLOps/
├── data/                    # Données
│   └── spam_ham_dataset.csv # Dataset réel (101,595 emails)
├── models/                  # Modèles entraînés
│   ├── spam_model.pkl      # Modèle Logistic Regression
│   └── vectorizer.pkl      # Vectorizer TF-IDF
├── scripts/                # Scripts
│   ├── train.py           # Entraînement
│   ├── predict.py         # Prédiction
│   └── evaluate.py        # Évaluation
├── dashboard/              # Dashboard Streamlit
│   ├── app.py             # Application principale
│   └── README.md          # Documentation dashboard
├── test_spam_detector.py   # Tests unitaires
├── test_performance.py     # Tests de performance
├── setup.sh               # Setup Git/DVC
├── Makefile               # Automatisation
├── requirements.txt       # Dépendances
└── README.md             # Documentation
```

## Technologies
- **Python** : pandas, scikit-learn, numpy
- **Git** : Versioning du code
- **DVC** : Versioning des données
- **Make** : Automatisation
- **Pytest** : Tests

## Setup initial
```bash
# Setup Git et DVC
./setup.sh

# Installation des dépendances
make install
```

## Commandes principales
```bash
# Entraînement
make train

# Tests
make test              # Tests unitaires
make test-performance  # Tests de performance (accuracy >= 0.8)
make test-all         # Tous les tests

# Prédiction
make predict

# Dashboard
make dashboard        # Lancer le dashboard Streamlit

# Évaluation
make evaluate
```

## Pipeline complet
1. **Data** : Charger spam_ham_dataset.csv (101,595 emails)
2. **Train** : Entraîner Logistic Regression avec TF-IDF
3. **Test** : Évaluer le modèle (accuracy >= 0.8, precision, recall, f1-score)
4. **Predict** : Prédire spam/ham sur nouveaux emails
5. **Dashboard** : Visualiser les résultats avec Streamlit éco-conçu

## Dataset
- **Source** : Dataset réel spam/ham
- **Taille** : 101,595 emails
- **Colonnes** : label, text, label_num
- **Classes** : spam (1), ham (0)