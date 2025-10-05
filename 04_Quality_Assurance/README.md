# TP 4 - Quality Assurance (QA) et Tests

## 🎯 **Objectif**
Mettre en œuvre la QA complète sur le projet spam-detector (TP3 - Régression Logistique).

## 📋 **Tâches Demandées**

1. ✅ **Reprendre le modèle Logistic Regression** (TP3)
2. ✅ **Rédiger un scénario de test vertical**
3. ✅ **Rédiger un scénario de test horizontal**
4. ✅ **Effectuer une remontée de bug**
5. ✅ **Coder une petite API d'analyse d'email**

## 📁 **Structure du Projet**

```
04_Quality_Assurance/
├── api_analysis/
│   ├── spam_api.py          # API Flask pour analyse d'emails
│   └── test_api.py          # Tests automatisés de l'API
├── bug_reports/
│   └── bug_reports.md       # Rapports de bugs documentés
├── docs/
│   └── TP4_QA_Documentation.md  # Documentation complète QA
├── test_scenarios/
│   └── test_scenarios.md    # Scénarios de test vertical/horizontal
├── requirements.txt         # Dépendances Python
├── Makefile                 # Commandes automatisées
└── README.md               # Ce fichier
```

## 🚀 **Utilisation**

### **Prérequis**
- TP3 complété avec modèle entraîné
- Python 3.9+
- Flask et requests installés

### **Installation**
```bash
cd 04_Quality_Assurance
make install
```

### **Lancer l'API**
```bash
make api
```

### **Tests**
```bash
# Tests automatisés
make test-api-python

# Tests individuels
make test-api          # Test email spam
make test-api-ham      # Test email ham
make test-api-health   # Test endpoint health

# Pipeline complet
make qa-complete
```

## 🧪 **Scénarios de Test**

### **Test Vertical**
Pipeline complet: TP3 → TP4
- Entraînement modèle (TP3)
- Test performances (TP3)
- Dashboard (TP3)
- API (TP4)

### **Test Horizontal**
Multi-fonctionnalités:
- Cohérence métriques
- Types d'emails variés
- Robustesse interface
- Intégration composants

## 🐛 **Bugs Identifiés**

1. **Gestion emails vides** - Corrigé
2. **Chemins fichiers relatifs** - Corrigé

Voir `bug_reports/bug_reports.md` pour détails.

## 📊 **API Endpoints**

- `GET /` - Informations API
- `GET /health` - Statut santé
- `POST /predict` - Analyse email

### **Exemple d'utilisation**
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Free money! Click here now!"}'
```

## ✅ **Livrables**

| Élément | Statut | Fichier |
|---------|--------|---------|
| Scénario vertical | ✅ | `test_scenarios/test_scenarios.md` |
| Scénario horizontal | ✅ | `test_scenarios/test_scenarios.md` |
| Rapport de bug | ✅ | `bug_reports/bug_reports.md` |
| API email | ✅ | `api_analysis/spam_api.py` |

## 🎯 **Résultat Pédagogique**

- ✅ Mise en pratique QA sur modèle IA
- ✅ Culture Agile: test → feedback → amélioration
- ✅ Outils versioning et CI/CD dans QA
- ✅ Validation pipeline MLOps complet

---

**TP 4 - Quality Assurance: ✅ COMPLET**
