#!/usr/bin/env python3
"""
Tests de performance pour le spam detector
Valide que le modèle atteint les critères de performance requis
"""

import pytest
import joblib
import pandas as pd
import os
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def test_model_performance():
    """Test de performance du modèle - Accuracy >= 0.8"""
    if not os.path.exists('models/spam_model.pkl'):
        pytest.skip("Modèle non trouvé. Exécutez d'abord: make train")
    
    # Charger les données
    if os.path.exists('data/spam_ham_dataset.csv'):
        df = pd.read_csv('data/spam_ham_dataset.csv')
        df = df.rename(columns={'text': 'email', 'label': 'label'})
    else:
        df = pd.read_csv('data/emails.csv')
    
    # Charger le modèle et vectorizer
    model = joblib.load('models/spam_model.pkl')
    vectorizer = joblib.load('models/vectorizer.pkl')
    
    # Préparer les données
    X = vectorizer.transform(df['email'])
    y = df['label']
    
    # Prédictions
    y_pred = model.predict(X)
    
    # Métriques
    accuracy = accuracy_score(y, y_pred)
    precision = precision_score(y, y_pred, pos_label='spam')
    recall = recall_score(y, y_pred, pos_label='spam')
    f1 = f1_score(y, y_pred, pos_label='spam')
    
    # Tests de performance (critères du cours)
    assert accuracy >= 0.8, f"Accuracy trop faible: {accuracy:.2f} (minimum: 0.8)"
    assert precision >= 0.7, f"Precision trop faible: {precision:.2f} (minimum: 0.7)"
    assert recall >= 0.7, f"Recall trop faible: {recall:.2f} (minimum: 0.7)"
    assert f1 >= 0.7, f"F1-score trop faible: {f1:.2f} (minimum: 0.7)"
    
    print(f"✅ Performance validée:")
    print(f"   Accuracy: {accuracy:.2f}")
    print(f"   Precision: {precision:.2f}")
    print(f"   Recall: {recall:.2f}")
    print(f"   F1-Score: {f1:.2f}")

def test_model_robustness():
    """Test de robustesse du modèle sur emails courts"""
    if not os.path.exists('models/spam_model.pkl'):
        pytest.skip("Modèle non trouvé")
    
    model = joblib.load('models/spam_model.pkl')
    vectorizer = joblib.load('models/vectorizer.pkl')
    
    # Test avec des emails courts (cas extrêmes)
    test_emails = [
        "Free money!",
        "Meeting at 3pm",
        "URGENT!",
        "Thanks",
        "You won a lottery!",
        "Project update: everything on track"
    ]
    
    for email in test_emails:
        prediction = model.predict(vectorizer.transform([email]))[0]
        assert prediction in ['spam', 'ham'], f"Prédiction invalide: {prediction}"
    
    print("✅ Robustesse validée sur emails courts")

def test_model_files_exist():
    """Test que tous les fichiers nécessaires existent"""
    assert os.path.exists('models/spam_model.pkl'), "Modèle spam_model.pkl manquant"
    assert os.path.exists('models/vectorizer.pkl'), "Vectorizer vectorizer.pkl manquant"
    print("✅ Tous les fichiers de modèle présents")

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
