# 📧 Spam Detector Dashboard

Dashboard éco-conçu pour visualiser les résultats du modèle de détection de spam.

## 🌱 Éco-conception

- **Visualisations minimales** : Seulement les graphiques essentiels
- **Cache intelligent** : Données et modèles mis en cache pour l'efficacité
- **Interface légère** : CSS minimal, pas d'animations inutiles
- **Performance optimisée** : Chargement rapide et consommation réduite

## 🚀 Utilisation

### Lancer le dashboard
```bash
make dashboard
```

### Ou directement
```bash
streamlit run dashboard/app.py
```

## 📊 Fonctionnalités

### Métriques de Performance
- **Accuracy** : Précision globale du modèle
- **Precision** : Précision sur les spams détectés
- **Recall** : Rappel des spams réels
- **F1-Score** : Score F1 harmonique

### Visualisations
- **Matrice de Confusion** : Visualisation des vrais/faux positifs/négatifs
- **Distribution des Classes** : Répartition Ham vs Spam
- **Test en Temps Réel** : Analyse d'emails en direct

### Test Interactif
- Saisie d'email en temps réel
- Prédiction instantanée
- Score de confiance
- Barre de progression

## 🎯 Objectifs Pédagogiques

1. **Agilité** : Interface simple et rapide
2. **Éco-conception** : Optimisé pour la performance
3. **MLOps** : Intégration complète du pipeline
4. **Visualisation** : Présentation claire des résultats

## 🔧 Architecture

```
dashboard/
├── app.py          # Application Streamlit principale
├── README.md       # Documentation
└── (fichiers générés automatiquement)
```

## 📈 Performance

- **Modèle** : Logistic Regression avec TF-IDF
- **Dataset** : 101,595 emails
- **Accuracy** : >98%
- **Temps de chargement** : <2 secondes

## 🌍 Impact Environnemental

- **Interface minimaliste** : Réduction de la consommation
- **Cache efficace** : Moins de calculs répétés
- **Visualisations optimisées** : Graphiques légers
- **Code propre** : Maintenance facilitée

---

*Dashboard créé dans le cadre du TP MLOps - Agilité & IA*
