#!/usr/bin/env python3
"""
API Flask pour l'analyse d'emails spam/ham
TP 4 - Quality Assurance
"""

from flask import Flask, request, jsonify
import joblib
import os

app = Flask(__name__)

# Charger le modèle et vectorizer (chemin relatif vers TP3)
model_path = '../03_Agilite_IA_MLOps/models/spam_model.pkl'
vectorizer_path = '../03_Agilite_IA_MLOps/models/vectorizer.pkl'

if os.path.exists(model_path) and os.path.exists(vectorizer_path):
    model = joblib.load(model_path)
    vectorizer = joblib.load(vectorizer_path)
    print("✅ Modèle chargé avec succès")
else:
    print("❌ Modèle non trouvé. Exécutez d'abord: make train dans TP3")
    model = None
    vectorizer = None

@app.route('/')
def home():
    return jsonify({
        "message": "API Spam Detector - TP 4 QA",
        "version": "1.0",
        "endpoints": ["/predict", "/health"]
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "model_loaded": model is not None
    })

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Vérifier que le modèle est chargé
        if model is None or vectorizer is None:
            return jsonify({
                "error": "Modèle non disponible. Entraînez d'abord le modèle dans TP3."
            }), 500
        
        # Récupérer le texte de l'email
        data = request.get_json()
        if not data or 'text' not in data:
            return jsonify({
                "error": "Champ 'text' manquant dans la requête"
            }), 400
        
        email_text = data['text']
        
        # Vérifier que le texte n'est pas vide
        if not email_text.strip():
            return jsonify({
                "error": "Le texte de l'email ne peut pas être vide"
            }), 400
        
        # Prédiction
        email_vector = vectorizer.transform([email_text])
        prediction = model.predict(email_vector)[0]
        probability = model.predict_proba(email_vector)[0]
        
        # Retourner le résultat
        return jsonify({
            "email": email_text,
            "label": prediction,  # Format demandé dans le TP
            "confidence": float(max(probability)),
            "probabilities": {
                "ham": float(probability[0]),
                "spam": float(probability[1])
            }
        })
        
    except Exception as e:
        return jsonify({
            "error": f"Erreur lors de la prédiction: {str(e)}"
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
