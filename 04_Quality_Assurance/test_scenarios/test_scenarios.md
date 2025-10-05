# Scénarios de Test - TP 4 QA

## 🧪 **Test Vertical - Pipeline Complet**

### **Objectif**
Vérifier une chaîne fonctionnelle complète du modèle et du dashboard.

### **Prérequis**
- TP3 complété avec modèle entraîné
- Fichiers `spam_model.pkl` et `vectorizer.pkl` dans TP3/models/

### **Étapes**
1. **Entraînement du modèle** (TP3)
   ```bash
   cd ../03_Agilite_IA_MLOps
   make train
   ```

2. **Test des performances** (TP3)
   ```bash
   make test-performance
   ```

3. **Test du dashboard** (TP3)
   ```bash
   make dashboard
   ```

4. **Test de l'API** (TP4)
   ```bash
   cd ../04_Quality_Assurance
   python api_analysis/spam_api.py
   ```

5. **Validation des résultats**
   - Accuracy ≥ 80%
   - API répond correctement
   - Dashboard fonctionnel

---

## 🔄 **Test Horizontal - Multi-Fonctionnalités**

### **Objectif**
Tester plusieurs fonctionnalités similaires ou liées entre elles.

### **Tests**

#### **Test 1: Cohérence des Métriques**
- Comparer accuracy TP3 vs TP4
- Vérifier cohérence dashboard vs API
- Valider precision/recall/F1-score

#### **Test 2: Types d'Emails**
- Email court: "Free money!"
- Email long: Texte complet du dataset
- Email spécial: "URGENT!!! $$$"
- Email français: "Réunion demain"

#### **Test 3: Robustesse**
- Test sur différentes tailles d'écran
- Test de réactivité interface
- Test de cache données/modèles

#### **Test 4: Intégration**
- TP3 → TP4 fonctionnent ensemble
- Chemins de fichiers cohérents
- Gestion d'erreurs appropriée

---

## ✅ **Critères de Succès**

- ✅ Pipeline complet fonctionnel
- ✅ Accuracy ≥ 80%
- ✅ API répond aux requêtes
- ✅ Dashboard affiche métriques
- ✅ Tests automatisés passent
- ✅ Gestion d'erreurs appropriée
