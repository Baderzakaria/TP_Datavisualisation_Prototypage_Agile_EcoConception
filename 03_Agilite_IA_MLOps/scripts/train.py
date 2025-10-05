#!/usr/bin/env python3
"""
Script d'entraînement simple pour spam detector
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

def load_data():
    """Charger les données emails"""
    # Essayer de charger le dataset réel
    if os.path.exists('data/spam_ham_dataset.csv'):
        print("📧 Chargement du dataset spam/ham...")
        df = pd.read_csv('data/spam_ham_dataset.csv')
        # Renommer les colonnes pour uniformité
        df = df.rename(columns={'text': 'email', 'label': 'label'})
        return df
    
    # Créer des données d'exemple si le fichier n'existe pas
    elif not os.path.exists('data/emails.csv'):
        print("Création de données d'exemple...")
        os.makedirs('data', exist_ok=True)
        
        # Données d'exemple
        emails = [
            "Get rich quick! Free money now!",
            "Meeting tomorrow at 3pm",
            "You won a lottery! Click here!",
            "Project update: everything on track",
            "URGENT: Verify your account now!",
            "Thanks for the meeting yesterday",
            "Free viagra! Order now!",
            "Can we schedule a call next week?",
            "Congratulations! You're selected!",
            "Please review the attached document"
        ]
        
        labels = ['spam', 'ham', 'spam', 'ham', 'spam', 'ham', 'spam', 'ham', 'spam', 'ham']
        
        df = pd.DataFrame({'email': emails, 'label': labels})
        df.to_csv('data/emails.csv', index=False)
    
    return pd.read_csv('data/emails.csv')

def train_model():
    """Entraîner le modèle"""
    print("📧 Chargement des données...")
    df = load_data()
    
    print("🔧 Préparation des données...")
    X = df['email']
    y = df['label']
    
    # Vectorisation TF-IDF
    vectorizer = TfidfVectorizer(max_features=1000)
    X_vectorized = vectorizer.fit_transform(X)
    
    # Division train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X_vectorized, y, test_size=0.2, random_state=42
    )
    
    print("🤖 Entraînement du modèle...")
    model = LogisticRegression(random_state=42)
    model.fit(X_train, y_train)
    
    print("📊 Évaluation...")
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Accuracy: {accuracy:.2f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    # Sauvegarder le modèle
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/spam_model.pkl')
    joblib.dump(vectorizer, 'models/vectorizer.pkl')
    
    print("✅ Modèle sauvegardé dans models/")
    
    return model, vectorizer

if __name__ == "__main__":
    train_model()
