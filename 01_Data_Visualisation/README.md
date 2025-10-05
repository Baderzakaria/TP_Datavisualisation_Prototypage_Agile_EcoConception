# TP - Data Cleaning & Visualisation

## Objectif
Clean a dataset and propose relevant graphs based on a hypothesis: **Quels sont les caractéristiques qui influent le plus sur le prix de vente d'un ordinateur ?**

## Checklist
- [ ] Importer un dataset et le nettoyer (valeurs manquantes, doublons, outliers)
- [ ] Formuler une hypothèse
- [ ] Créer des visualisations pertinentes (histogrammes, courbes, nuages de points, etc.)
- [ ] Analyser et interpréter les résultats

## Structure du projet
```
01_Data_Visualisation/
├── data/                    # Datasets bruts et nettoyés
│   ├── raw/                # Données originales
│   └── processed/           # Données nettoyées
├── notebooks/              # Notebooks Jupyter
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   └── 03_visualization.ipynb
├── scripts/                # Scripts Python
│   ├── data_cleaning.py
│   └── visualization.py
├── visualizations/         # Graphiques générés
│   ├── plots/
│   └── reports/
├── results/                # Résultats et analyses
│   ├── analysis_report.md
│   └── findings.md
└── docs/                   # Documentation
    ├── methodology.md
    └── hypothesis.md
```

## Hypothèses à tester
1. **Processeur** : Les ordinateurs avec des processeurs plus puissants ont des prix plus élevés
2. **Mémoire RAM** : Plus de RAM = prix plus élevé
3. **Stockage** : Les SSD sont plus chers que les HDD
4. **Marque** : Certaines marques sont plus chères que d'autres
5. **Taille d'écran** : Les écrans plus grands augmentent le prix

## Outils recommandés
- **Python** : pandas, numpy, matplotlib, seaborn, plotly
- **Jupyter Notebook** pour l'exploration interactive
- **Git** pour le versioning

## Étapes de travail
1. **Exploration** : Comprendre la structure des données
2. **Nettoyage** : Gérer les valeurs manquantes, doublons, outliers
3. **Analyse** : Corrélations et statistiques descriptives
4. **Visualisation** : Créer des graphiques pertinents
5. **Interprétation** : Analyser les résultats et valider les hypothèses
