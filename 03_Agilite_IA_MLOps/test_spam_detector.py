#!/usr/bin/env python3
"""
Tests simples pour le spam detector
"""

import pytest
import os
import pandas as pd
from scripts.train import load_data, train_model

def test_data_loading():
    """Test du chargement des données"""
    df = load_data()
    assert len(df) > 0, "Le dataset ne doit pas être vide"
    assert 'email' in df.columns, "La colonne 'email' doit exister"
    assert 'label' in df.columns, "La colonne 'label' doit exister"
    assert df['label'].isin(['spam', 'ham']).all(), "Les labels doivent être 'spam' ou 'ham'"

def test_model_training():
    """Test de l'entraînement du modèle"""
    # Vérifier que le modèle peut être entraîné
    try:
        train_model()
        assert os.path.exists('models/spam_model.pkl'), "Le modèle doit être sauvegardé"
        assert os.path.exists('models/vectorizer.pkl'), "Le vectorizer doit être sauvegardé"
    except Exception as e:
        pytest.fail(f"L'entraînement a échoué: {e}")

def test_data_format():
    """Test du format des données"""
    df = load_data()
    # Vérifier que les emails ne sont pas vides
    assert df['email'].str.len().min() > 0, "Les emails ne doivent pas être vides"
    # Vérifier la distribution des labels
    label_counts = df['label'].value_counts()
    assert len(label_counts) >= 2, "Il doit y avoir au moins 2 classes"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
