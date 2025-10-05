#!/usr/bin/env python3
"""
SmartPrice AI - Real Estate Price Predictor
TP 5 - Implementation complète
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
import json
from datetime import datetime

class SmartPriceAI:
    def __init__(self):
        self.model = GradientBoostingRegressor(
            n_estimators=200,
            learning_rate=0.1,
            max_depth=6,
            random_state=42
        )
        self.scaler = StandardScaler()
        self.feature_columns = [
            'surface', 'rooms', 'bedrooms', 'bathrooms',
            'floor', 'elevator', 'parking', 'balcony',
            'terrace', 'garden', 'pool', 'garage',
            'district_score', 'transport_score', 'school_score',
            'commerce_score', 'year_built', 'renovation_year'
        ]
        # World real estate feature columns
        self.world_feature_columns = [
            'apartment_total_area', 'apartment_rooms', 'apartment_bedrooms', 
            'apartment_bathrooms', 'apartment_floor', 'building_total_floors',
            'building_construction_year', 'country_encoded', 'location_encoded'
        ]
        self.district_scores = {
            'Paris 1er': 9.5, 'Paris 2e': 9.3, 'Paris 3e': 8.8,
            'Paris 4e': 9.0, 'Paris 5e': 8.9, 'Paris 6e': 9.2,
            'Paris 7e': 9.1, 'Paris 8e': 9.4, 'Paris 9e': 8.7,
            'Paris 10e': 7.5, 'Paris 11e': 8.2, 'Paris 12e': 7.8,
            'Paris 13e': 7.2, 'Paris 14e': 8.0, 'Paris 15e': 8.5,
            'Paris 16e': 9.0, 'Paris 17e': 8.3, 'Paris 18e': 7.0,
            'Paris 19e': 6.8, 'Paris 20e': 6.5
        }
        self.country_scores = {}
        self.location_scores = {}
    
    def create_sample_data(self, n_samples=1000):
        """Créer des données d'exemple pour la démonstration"""
        np.random.seed(42)
        
        data = {
            'surface': np.random.normal(60, 20, n_samples).astype(int),
            'rooms': np.random.randint(1, 6, n_samples),
            'bedrooms': np.random.randint(1, 4, n_samples),
            'bathrooms': np.random.randint(1, 3, n_samples),
            'floor': np.random.randint(0, 10, n_samples),
            'elevator': np.random.choice([0, 1], n_samples, p=[0.3, 0.7]),
            'parking': np.random.choice([0, 1], n_samples, p=[0.6, 0.4]),
            'balcony': np.random.choice([0, 1], n_samples, p=[0.4, 0.6]),
            'terrace': np.random.choice([0, 1], n_samples, p=[0.8, 0.2]),
            'garden': np.random.choice([0, 1], n_samples, p=[0.9, 0.1]),
            'pool': np.random.choice([0, 1], n_samples, p=[0.95, 0.05]),
            'garage': np.random.choice([0, 1], n_samples, p=[0.7, 0.3]),
            'district': np.random.choice(list(self.district_scores.keys()), n_samples),
            'year_built': np.random.randint(1950, 2020, n_samples),
            'renovation_year': np.random.randint(2000, 2024, n_samples)
        }
        
        df = pd.DataFrame(data)
        
        # Calculer les scores géographiques
        df['district_score'] = df['district'].map(self.district_scores)
        df['transport_score'] = np.random.uniform(6, 10, n_samples)
        df['school_score'] = np.random.uniform(6, 10, n_samples)
        df['commerce_score'] = np.random.uniform(6, 10, n_samples)
        
        # Calculer le prix basé sur les caractéristiques
        base_price = (
            df['surface'] * 10000 +  # Prix de base par m²
            df['rooms'] * 50000 +    # Bonus par pièce
            df['district_score'] * 20000 +  # Bonus district
            df['elevator'] * 30000 +  # Bonus ascenseur
            df['parking'] * 20000 +   # Bonus parking
            df['balcony'] * 15000 +   # Bonus balcon
            df['terrace'] * 25000 +   # Bonus terrasse
            df['garden'] * 40000 +    # Bonus jardin
            df['pool'] * 80000 +      # Bonus piscine
            df['garage'] * 15000      # Bonus garage
        )
        
        # Ajouter de la variabilité
        price_variation = np.random.normal(1, 0.2, n_samples)
        df['price'] = (base_price * price_variation).astype(int)
        
        return df
    
    def preprocess_world_data(self, df):
        """Preprocess world real estate data"""
        df_processed = df.copy()
        
        # Clean and convert area data - handle both string and numeric values
        if 'apartment_total_area' in df_processed.columns:
            if df_processed['apartment_total_area'].dtype == 'object':
                df_processed['apartment_total_area'] = df_processed['apartment_total_area'].str.extract(r'(\d+)')[0].astype(float)
            else:
                df_processed['apartment_total_area'] = df_processed['apartment_total_area'].astype(float)
        else:
            df_processed['apartment_total_area'] = 100.0  # Default value
            
        if 'apartment_living_area' in df_processed.columns:
            if df_processed['apartment_living_area'].dtype == 'object':
                df_processed['apartment_living_area'] = df_processed['apartment_living_area'].str.extract(r'(\d+)')[0].astype(float)
            else:
                df_processed['apartment_living_area'] = df_processed['apartment_living_area'].astype(float)
        else:
            df_processed['apartment_living_area'] = df_processed['apartment_total_area']  # Use total area as fallback
        
        # Fill missing values
        df_processed['apartment_total_area'] = df_processed['apartment_total_area'].fillna(
            df_processed['apartment_living_area']
        )
        df_processed['apartment_rooms'] = df_processed['apartment_rooms'].fillna(1)
        df_processed['apartment_bedrooms'] = df_processed['apartment_bedrooms'].fillna(1)
        df_processed['apartment_bathrooms'] = df_processed['apartment_bathrooms'].fillna(1)
        df_processed['apartment_floor'] = df_processed['apartment_floor'].fillna(1)
        df_processed['building_total_floors'] = df_processed['building_total_floors'].fillna(5)
        df_processed['building_construction_year'] = df_processed['building_construction_year'].fillna(2000)
        
        # Calculate property age
        df_processed['property_age'] = 2024 - df_processed['building_construction_year']
        df_processed['property_age'] = df_processed['property_age'].clip(lower=0, upper=100)
        
        # Encode countries based on average price per country
        country_avg_price = df_processed.groupby('country')['price_in_USD'].mean().sort_values(ascending=False)
        country_encoding = {country: i for i, country in enumerate(country_avg_price.index)}
        df_processed['country_encoded'] = df_processed['country'].map(country_encoding)
        
        # Encode locations based on average price per location
        location_avg_price = df_processed.groupby('location')['price_in_USD'].mean().sort_values(ascending=False)
        location_encoding = {location: i for i, location in enumerate(location_avg_price.index)}
        df_processed['location_encoded'] = df_processed['location'].map(location_encoding)
        
        # Handle remaining NaN values in encoded columns
        df_processed['country_encoded'] = df_processed['country_encoded'].fillna(0)
        df_processed['location_encoded'] = df_processed['location_encoded'].fillna(0)
        
        # Calculate price per square meter
        df_processed['price_per_sqm'] = df_processed['price_in_USD'] / df_processed['apartment_total_area']
        
        # Remove outliers (properties with extreme prices per sqm)
        price_per_sqm_q1 = df_processed['price_per_sqm'].quantile(0.25)
        price_per_sqm_q3 = df_processed['price_per_sqm'].quantile(0.75)
        iqr = price_per_sqm_q3 - price_per_sqm_q1
        lower_bound = price_per_sqm_q1 - 1.5 * iqr
        upper_bound = price_per_sqm_q3 + 1.5 * iqr
        
        df_processed = df_processed[
            (df_processed['price_per_sqm'] >= lower_bound) & 
            (df_processed['price_per_sqm'] <= upper_bound)
        ]
        
        # Select features for world data
        world_features = [
            'apartment_total_area', 'apartment_rooms', 'apartment_bedrooms', 
            'apartment_bathrooms', 'apartment_floor', 'building_total_floors',
            'property_age', 'country_encoded', 'location_encoded'
        ]
        
        X = df_processed[world_features]
        y = df_processed['price_in_USD']
        
        # Final check for NaN values
        X = X.fillna(X.median())
        
        return X, y, df_processed
    
    def preprocess_data(self, df):
        """Preprocess data - automatically detect data type"""
        # Check if this is world real estate data
        if 'price_in_USD' in df.columns and 'country' in df.columns:
            print("🌍 Detected world real estate data - using world preprocessing")
            return self.preprocess_world_data(df)
        else:
            print("🏠 Detected local real estate data - using local preprocessing")
            return self.preprocess_local_data(df)
    
    def preprocess_local_data(self, df):
        """Preprocess local real estate data (original method)"""
        df_processed = df.copy()
        
        # Calculer l'âge de la propriété
        df_processed['age_property'] = 2024 - df_processed['year_built']
        df_processed['years_since_renovation'] = 2024 - df_processed['renovation_year']
        
        # Ajouter des features calculées
        df_processed['price_per_sqm'] = df_processed['price'] / df_processed['surface']
        df_processed['rooms_per_sqm'] = df_processed['rooms'] / df_processed['surface']
        
        # Sélectionner les features pour le modèle
        X = df_processed[self.feature_columns]
        y = df_processed['price']
        
        return X, y
    
    def train(self, X, y):
        """Entraîner le modèle"""
        # Normalisation des features
        X_scaled = self.scaler.fit_transform(X)
        
        # Entraînement
        self.model.fit(X_scaled, y)
        
        # Validation croisée
        cv_scores = cross_val_score(self.model, X_scaled, y, cv=5, scoring='r2')
        
        print(f"✅ Modèle entraîné avec succès")
        print(f"📊 Score R² moyen: {cv_scores.mean():.3f} (±{cv_scores.std()*2:.3f})")
        
        return cv_scores
    
    def predict(self, X):
        """Prédire les prix"""
        X_scaled = self.scaler.transform(X)
        predictions = self.model.predict(X_scaled)
        return predictions
    
    def evaluate(self, X_test, y_test):
        """Évaluer les performances"""
        predictions = self.predict(X_test)
        
        mae = mean_absolute_error(y_test, predictions)
        r2 = r2_score(y_test, predictions)
        
        # Calculer l'erreur relative
        relative_error = (mae / y_test.mean()) * 100
        
        print(f"📈 Évaluation du modèle:")
        print(f"   • MAE: {mae:,.0f}€")
        print(f"   • R²: {r2:.3f}")
        print(f"   • Erreur relative: {relative_error:.1f}%")
        
        return {
            'mae': mae,
            'r2': r2,
            'relative_error': relative_error,
            'predictions': predictions
        }
    
    def get_feature_importance(self):
        """Obtenir l'importance des features"""
        importance = dict(zip(self.feature_columns, self.model.feature_importances_))
        return sorted(importance.items(), key=lambda x: x[1], reverse=True)
    
    def save_model(self, path='models/smartprice_model.pkl'):
        """Sauvegarder le modèle"""
        model_data = {
            'model': self.model,
            'scaler': self.scaler,
            'feature_columns': self.feature_columns,
            'district_scores': self.district_scores,
            'trained_at': datetime.now().isoformat()
        }
        joblib.dump(model_data, path)
        print(f"💾 Modèle sauvegardé: {path}")
    
    def load_model(self, path='models/smartprice_model.pkl'):
        """Charger le modèle"""
        model_data = joblib.load(path)
        self.model = model_data['model']
        self.scaler = model_data['scaler']
        self.feature_columns = model_data['feature_columns']
        self.district_scores = model_data['district_scores']
        print(f"📂 Modèle chargé: {path}")
        print(f"🕒 Entraîné le: {model_data['trained_at']}")

def main():
    """Fonction principale pour démonstration"""
    print("🏠 SmartPrice AI - Real Estate Price Predictor")
    print("=" * 50)
    
    # Initialiser le modèle
    ai = SmartPriceAI()
    
    # Créer des données d'exemple
    print("📊 Création des données d'exemple...")
    df = ai.create_sample_data(1000)
    print(f"   • {len(df)} propriétés générées")
    print(f"   • Prix moyen: {df['price'].mean():,.0f}€")
    print(f"   • Surface moyenne: {df['surface'].mean():.0f}m²")
    
    # Préprocessing
    print("\n🔧 Préprocessing des données...")
    X, y = ai.preprocess_data(df)
    print(f"   • {X.shape[1]} features sélectionnées")
    
    # Division train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Entraînement
    print("\n🚀 Entraînement du modèle...")
    cv_scores = ai.train(X_train, y_train)
    
    # Évaluation
    print("\n📈 Évaluation sur le test set...")
    results = ai.evaluate(X_test, y_test)
    
    # Importance des features
    print("\n🎯 Top 5 features les plus importantes:")
    feature_importance = ai.get_feature_importance()
    for i, (feature, importance) in enumerate(feature_importance[:5]):
        print(f"   {i+1}. {feature}: {importance:.3f}")
    
    # Sauvegarde
    print("\n💾 Sauvegarde du modèle...")
    ai.save_model()
    
    # Exemple de prédiction
    print("\n🔮 Exemple de prédiction:")
    sample_property = X_test.iloc[0:1]
    predicted_price = ai.predict(sample_property)[0]
    actual_price = y_test.iloc[0]
    
    print(f"   • Propriété: {sample_property['surface'].iloc[0]}m², {sample_property['rooms'].iloc[0]} pièces")
    print(f"   • Prix prédit: {predicted_price:,.0f}€")
    print(f"   • Prix réel: {actual_price:,.0f}€")
    print(f"   • Erreur: {abs(predicted_price - actual_price):,.0f}€")
    
    print("\n✅ Démonstration terminée!")

if __name__ == "__main__":
    main()
