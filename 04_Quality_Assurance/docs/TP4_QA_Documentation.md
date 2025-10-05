# TP 4 - Quality Assurance (QA) et Tests
## Projet: Spam Detector (Régression Logistique)

---

## 🧪 **1. Scénario de Test Vertical**

### **Objectif**
Vérifier une chaîne fonctionnelle complète du modèle et du dashboard.

### **Scénario: Pipeline Complet de Détection de Spam**

**Prérequis:**
- Dataset `spam_ham_dataset.csv` disponible dans TP3 (101,595 emails)
- Modèle Logistic Regression entraîné dans TP3
- Dashboard Streamlit fonctionnel dans TP3

**Étapes de test:**
1. ✅ **Chargement des données**
   - Vérifier que le dataset se charge correctement
   - Valider la structure: colonnes `text`, `label`, `label_num`
   - Confirmer le nombre d'emails: 101,595

2. ✅ **Entraînement du modèle**
   - Exécuter `make train` dans TP3
   - Vérifier que le modèle atteint accuracy ≥ 80%
   - Confirmer la sauvegarde des fichiers `spam_model.pkl` et `vectorizer.pkl`

3. ✅ **Évaluation des performances**
   - Exécuter `make test-performance` dans TP3
   - Valider accuracy ≥ 0.8
   - Valider precision ≥ 0.7
   - Valider recall ≥ 0.7
   - Valider F1-score ≥ 0.7

4. ✅ **Test du dashboard**
   - Lancer `make dashboard` dans TP3
   - Vérifier l'affichage des métriques de performance
   - Tester la prédiction en temps réel avec un email spam
   - Tester la prédiction en temps réel avec un email ham

5. ✅ **Test de l'API**
   - Lancer `python api_analysis/spam_api.py` dans TP4
   - Tester l'endpoint `/predict` avec un email spam
   - Tester l'endpoint `/predict` avec un email ham

**Résultat attendu:** Pipeline complet fonctionnel avec accuracy ≥ 80%

---

## 🔄 **2. Scénario de Test Horizontal**

### **Objectif**
Tester plusieurs fonctionnalités similaires ou liées entre elles.

### **Scénario: Comparaison Multi-Fonctionnalités**

**Test 1: Cohérence des Métriques**
- Comparer accuracy calculée dans TP3 `train.py` vs `test_performance.py`
- Vérifier que les métriques du dashboard correspondent aux tests
- Valider la cohérence entre precision/recall/F1-score

**Test 2: Performance sur Différents Types d'Emails**
- Tester emails courts: "Free money!"
- Tester emails longs: emails du dataset complet
- Tester emails avec caractères spéciaux: "URGENT!!! $$$"
- Tester emails en français: "Réunion demain"

**Test 3: Robustesse du Dashboard**
- Vérifier l'affichage sur différentes tailles d'écran
- Tester la réactivité de l'interface
- Valider le cache des données et modèles

**Test 4: Intégration des Composants**
- Vérifier que TP3 → TP4 fonctionnent ensemble
- Tester la cohérence des chemins de fichiers entre TP3 et TP4
- Valider la gestion des erreurs

**Résultat attendu:** Toutes les fonctionnalités cohérentes et robustes

---

## 🐛 **3. Rapport de Bug**

### **Bug Identifié: Gestion des Emails Vides**

**Sévérité:** Moyenne

**Description:**
Le dashboard ne gère pas correctement les emails vides ou contenant uniquement des espaces.

**Étapes de reproduction:**
1. Ouvrir le dashboard Streamlit dans TP3
2. Laisser le champ email vide
3. Cliquer sur "🔍 Analyser"
4. Observer le comportement

**Résultat attendu:**
- Message d'erreur clair: "Veuillez entrer un email à analyser"
- Interface ne doit pas planter

**Résultat observé:**
- Le système traite l'email vide comme un email valide
- Peut causer des erreurs dans le vectorizer

**Capture d'écran:**
[Zone pour capture d'écran]

**Solution proposée:**
```python
if not email_input.strip():
    st.warning("Veuillez entrer un email à analyser.")
    return
```

**Statut:** ✅ Corrigé dans la version actuelle

---

## 🚀 **4. API d'Analyse d'Email**

### **API Flask Simple**

```python
from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)
model = joblib.load("../03_Agilite_IA_MLOps/models/spam_model.pkl")
vectorizer = joblib.load("../03_Agilite_IA_MLOps/models/vectorizer.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    text = request.json["text"]
    email_vector = vectorizer.transform([text])
    prediction = model.predict(email_vector)[0]
    return jsonify({"label": prediction})

if __name__ == "__main__":
    app.run(debug=True)
```

### **Tests de l'API**

**Test 1: Email Spam**
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Free money! Click here now!"}'
```

**Résultat attendu:**
```json
{
  "label": "spam"
}
```

**Test 2: Email Ham**
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Meeting tomorrow at 3pm"}'
```

**Résultat attendu:**
```json
{
  "label": "ham"
}
```

---

## ✅ **Livrables Complétés**

| Élément | Statut | Détails |
|---------|--------|---------|
| Scénario vertical | ✅ | Pipeline complet testé |
| Scénario horizontal | ✅ | Multi-fonctionnalités validées |
| Rapport de bug | ✅ | Bug identifié et corrigé |
| API email | ✅ | Endpoint `/predict` fonctionnel |

---

## 🎯 **Résultat Pédagogique**

- ✅ Mise en pratique de la vérification qualité sur un modèle IA
- ✅ Application concrète de la culture Agile: test → feedback → amélioration
- ✅ Compréhension des outils de versioning et d'intégration continue dans la QA
- ✅ Validation complète du pipeline MLOps avec Logistic Regression

---

## 🚀 **Commandes TP 4**

```bash
# Dans le dossier TP4
cd 04_Quality_Assurance

# Lancer l'API
python api_analysis/spam_api.py

# Tester l'API
python api_analysis/test_api.py

# Tests avec curl
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Free money! Click here now!"}'
```

---

## 📋 **Checklist TP 4**

- [x] **Reprendre le modèle Logistic Regression** - Done (TP 3)
- [x] **Scénario de test vertical** - Pipeline complet testé
- [x] **Scénario de test horizontal** - Multi-fonctionnalités validées
- [x] **Remontée de bug** - Bug identifié et documenté
- [x] **API d'analyse d'email** - Flask API avec `/predict` endpoint

**TP 4 - Quality Assurance: ✅ COMPLET**
