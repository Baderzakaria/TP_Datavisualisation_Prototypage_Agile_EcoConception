#!/usr/bin/env python3
"""
Script d'évaluation simple pour spam detector
"""

import pandas as pd
import joblib
import os
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

def evaluate_model():
    """Évaluer le modèle entraîné"""
    if not os.path.exists('models/spam_model.pkl'):
        print("❌ Modèle non trouvé. Exécutez d'abord: make train")
        return
    
    # Charger les données (essayer le dataset réel d'abord)
    if os.path.exists('data/spam_ham_dataset.csv'):
        df = pd.read_csv('data/spam_ham_dataset.csv')
        df = df.rename(columns={'text': 'email', 'label': 'label'})
    else:
        df = pd.read_csv('data/emails.csv')
    
    # Charger le modèle
    model = joblib.load('models/spam_model.pkl')
    vectorizer = joblib.load('models/vectorizer.pkl')
    
    # Préparer les données
    X = vectorizer.transform(df['email'])
    y = df['label']
    
    # Prédictions
    y_pred = model.predict(X)
    
    # Métriques
    accuracy = accuracy_score(y, y_pred)
    
    print("📊 Évaluation du modèle:")
    print("=" * 30)
    print(f"Dataset: {len(df)} emails")
    print(f"Accuracy: {accuracy:.2f}")
    print("\nClassification Report:")
    print(classification_report(y, y_pred))
    print("\nConfusion Matrix:")
    print(confusion_matrix(y, y_pred))

if __name__ == "__main__":
    evaluate_model()
