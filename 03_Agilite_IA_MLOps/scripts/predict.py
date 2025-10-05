#!/usr/bin/env python3
"""
Script de prédiction simple pour spam detector
"""

import joblib
import os

def predict_spam(email_text):
    """Prédire si un email est spam"""
    if not os.path.exists('models/spam_model.pkl'):
        print("❌ Modèle non trouvé. Exécutez d'abord: make train")
        return None
    
    # Charger le modèle et le vectorizer
    model = joblib.load('models/spam_model.pkl')
    vectorizer = joblib.load('models/vectorizer.pkl')
    
    # Prédiction
    email_vectorized = vectorizer.transform([email_text])
    prediction = model.predict(email_vectorized)[0]
    probability = model.predict_proba(email_vectorized)[0]
    
    return prediction, probability

if __name__ == "__main__":
    # Exemples de prédiction
    test_emails = [
        "Free money! Click here now!",
        "Meeting tomorrow at 2pm",
        "You won a prize! Claim now!"
    ]
    
    print("🔍 Prédictions de spam:")
    print("=" * 40)
    
    for email in test_emails:
        result = predict_spam(email)
        if result:
            prediction, probability = result
            spam_prob = probability[0]  # Probabilité spam
            print(f"Email: {email}")
            print(f"Prédiction: {prediction}")
            print(f"Probabilité spam: {spam_prob:.2f}")
            print("-" * 40)
