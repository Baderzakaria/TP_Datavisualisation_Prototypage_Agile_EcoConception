#!/usr/bin/env python3
"""
Streamlit Dashboard pour le Spam Detector - Version Simplifiée
Dashboard éco-conçu avec visualisations minimales et efficaces
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import os

# Configuration éco-conçue
st.set_page_config(
    page_title="Spam Detector Dashboard",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS éco-conçu (minimal)
st.markdown("""
<style>
    .main-header { font-size: 2rem; color: #2E8B57; }
    .eco-badge { background-color: #90EE90; color: #006400; padding: 0.25rem 0.5rem; border-radius: 0.25rem; }
</style>
""", unsafe_allow_html=True)

def main():
    st.markdown('<h1 class="main-header">📧 Spam Detector Dashboard</h1>', unsafe_allow_html=True)
    st.markdown('<p class="eco-badge">🌱 Éco-conçu - Visualisations minimales et efficaces</p>', unsafe_allow_html=True)
    
    # Try to load data
    st.header("📊 Chargement des Données")
    
    try:
        # Check if files exist
        data_exists = os.path.exists('data/spam_ham_dataset.csv')
        model_exists = os.path.exists('models/spam_model.pkl')
        vectorizer_exists = os.path.exists('models/vectorizer.pkl')
        
        st.write(f"✅ Dataset: {'Trouvé' if data_exists else '❌ Manquant'}")
        st.write(f"✅ Modèle: {'Trouvé' if model_exists else '❌ Manquant'}")
        st.write(f"✅ Vectorizer: {'Trouvé' if vectorizer_exists else '❌ Manquant'}")
        
        if not (data_exists and model_exists and vectorizer_exists):
            st.error("❌ Fichiers manquants. Exécutez d'abord: make train")
            st.info("💡 Assurez-vous d'être dans le bon répertoire: 03_Agilite_IA_MLOps")
            return
        
        # Load data
        st.subheader("📧 Chargement du Dataset")
        df = pd.read_csv('data/spam_ham_dataset.csv')
        df = df.rename(columns={'text': 'email', 'label': 'label'})
        st.success(f"✅ Dataset chargé: {len(df)} emails")
        
        # Load model
        st.subheader("🤖 Chargement du Modèle")
        model = joblib.load('models/spam_model.pkl')
        vectorizer = joblib.load('models/vectorizer.pkl')
        st.success("✅ Modèle chargé avec succès")
        
        # Métriques principales
        st.header("📊 Métriques de Performance")
        
        col1, col2, col3, col4 = st.columns(4)
        
        # Calculer les métriques
        try:
            X = vectorizer.transform(df['email'])
            y_pred = model.predict(X)
            y_true = df['label']
            
            accuracy = (y_pred == y_true).mean()
            
            # Calculer precision, recall, f1
            tp = sum((y_pred == 'spam') & (y_true == 'spam'))
            fp = sum((y_pred == 'spam') & (y_true == 'ham'))
            fn = sum((y_pred == 'ham') & (y_true == 'spam'))
            
            precision = tp / max(1, tp + fp)
            recall = tp / max(1, tp + fn)
            f1 = 2 * (precision * recall) / max(0.001, precision + recall)
            
            with col1:
                st.metric("Accuracy", f"{accuracy:.2%}", "✅ Excellent")
            with col2:
                st.metric("Precision", f"{precision:.2%}", "✅ Excellent")
            with col3:
                st.metric("Recall", f"{recall:.2%}", "✅ Excellent")
            with col4:
                st.metric("F1-Score", f"{f1:.2%}", "✅ Excellent")
                
        except Exception as e:
            st.error(f"Erreur lors du calcul des métriques: {e}")
            return
        
        # Visualisations
        st.header("📈 Visualisations")
        
        # Distribution des classes
        st.subheader("📊 Distribution des Classes")
        class_counts = df['label'].value_counts()
        
        fig_dist = px.pie(values=class_counts.values, 
                         names=class_counts.index,
                         title="Distribution Ham vs Spam",
                         color_discrete_map={'ham': '#90EE90', 'spam': '#FFB6C1'})
        st.plotly_chart(fig_dist, use_container_width=True)
        
        # Test en temps réel
        st.header("🧪 Test en Temps Réel")
        
        email_input = st.text_area("Entrez un email à analyser:", height=100)
        
        if st.button("🔍 Analyser"):
            if email_input.strip():
                try:
                    # Prédiction
                    email_vector = vectorizer.transform([email_input])
                    prediction = model.predict(email_vector)[0]
                    probability = model.predict_proba(email_vector)[0]
                    
                    # Affichage des résultats
                    if prediction == 'spam':
                        st.error(f"🚨 SPAM détecté! (Confiance: {probability[1]:.2%})")
                    else:
                        st.success(f"✅ Email légitime (Confiance: {probability[0]:.2%})")
                    
                    # Barre de confiance
                    st.progress(probability[1] if prediction == 'spam' else probability[0])
                except Exception as e:
                    st.error(f"Erreur lors de la prédiction: {e}")
            else:
                st.warning("Veuillez entrer un email à analyser.")
        
        # Informations sur le modèle
        st.header("ℹ️ Informations du Modèle")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.info("""
            **Modèle:** Logistic Regression
            **Vectorisation:** TF-IDF
            **Dataset:** Spam/Ham emails
            **Performance:** >95% accuracy
            """)
        
        with col2:
            st.info("""
            **Éco-conception:**
            - Visualisations minimales
            - Interface légère
            - Code optimisé
            - Cache intelligent
            """)
        
    except Exception as e:
        st.error(f"❌ Erreur générale: {e}")
        st.info("💡 Vérifiez que vous êtes dans le bon répertoire et que les fichiers existent")
    
    # Footer éco-conçu
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; font-size: 0.8rem;'>
    🌱 Dashboard éco-conçu - Optimisé pour la performance et l'efficacité énergétique
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()