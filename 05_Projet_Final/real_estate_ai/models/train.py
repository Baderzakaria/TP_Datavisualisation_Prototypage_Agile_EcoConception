#!/usr/bin/env python3
"""
Training script for Real Estate AI
TP 5 - Complete ML Pipeline
"""

import os
import sys
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
import json
from datetime import datetime

# Add the technical_implementation directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../technical_implementation'))

from smartprice_ai import SmartPriceAI

def load_or_generate_data():
    """Load world real estate data or generate new data"""
    # Try to load processed data first (from notebook)
    processed_data_path = '../../data/processed_world_real_estate_data.csv'
    world_data_path = '../../data/world_real_estate_data(147k).csv'
    local_data_path = 'real_estate_dataset.csv'
    
    if os.path.exists(processed_data_path):
        print(f"📂 Loading processed world real estate dataset: {processed_data_path}")
        df = pd.read_csv(processed_data_path)
        print(f"🌍 Processed dataset contains {len(df)} properties from {df['country'].nunique()} countries")
        print(f"💰 Price range: ${df['price_in_USD'].min():,.0f} - ${df['price_in_USD'].max():,.0f}")
        print(f"✅ Using pre-processed data with enhanced features")
        return df
    elif os.path.exists(world_data_path):
        print(f"📂 Loading raw world real estate dataset: {world_data_path}")
        df = pd.read_csv(world_data_path)
        print(f"🌍 Dataset contains {len(df)} properties from {df['country'].nunique()} countries")
        print(f"💰 Price range: ${df['price_in_USD'].min():,.0f} - ${df['price_in_USD'].max():,.0f}")
        return df
    elif os.path.exists(local_data_path):
        print(f"📂 Loading existing dataset: {local_data_path}")
        df = pd.read_csv(local_data_path)
    else:
        print("🔄 Generating new dataset...")
        ai = SmartPriceAI()
        df = ai.create_sample_data(15000)
        
        # Save dataset
        df.to_csv(local_data_path, index=False)
        print(f"💾 Dataset saved to: {local_data_path}")
    
    return df

def train_model():
    """Train the real estate price prediction model"""
    print("🏠 Real Estate AI - Training Pipeline")
    print("=" * 50)
    
    # Load data
    df = load_or_generate_data()
    print(f"📊 Dataset loaded: {len(df)} properties")
    
    # Display price range based on data type
    if 'price_in_USD' in df.columns:
        print(f"💰 Price range: ${df['price_in_USD'].min():,.0f} - ${df['price_in_USD'].max():,.0f}")
    else:
        print(f"💰 Price range: {df['price'].min():,}€ - {df['price'].max():,}€")
    
    # Initialize model
    ai = SmartPriceAI()
    
    # Preprocess data
    print("\n🔧 Preprocessing data...")
    preprocessing_result = ai.preprocess_data(df)
    
    # Handle different return types from preprocessing
    if len(preprocessing_result) == 3:  # World data returns (X, y, df_processed)
        X, y, df_processed = preprocessing_result
        print(f"✅ Features prepared: {X.shape[1]} features")
        print(f"📊 Data after preprocessing: {len(df_processed)} properties")
        print(f"💰 Price range after cleaning: ${y.min():,.0f} - ${y.max():,.0f}")
    else:  # Local data returns (X, y)
        X, y = preprocessing_result
        print(f"✅ Features prepared: {X.shape[1]} features")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"📊 Training set: {len(X_train)} samples")
    print(f"📊 Test set: {len(X_test)} samples")
    
    # Train model
    print("\n🚀 Training model...")
    cv_scores = ai.train(X_train, y_train)
    
    # Evaluate model
    print("\n📈 Evaluating model...")
    results = ai.evaluate(X_test, y_test)
    
    # Save model
    print("\n💾 Saving model...")
    os.makedirs('../models', exist_ok=True)
    ai.save_model('../models/real_estate_model.pkl')
    
    # Save results
    results_summary = {
        'training_date': datetime.now().isoformat(),
        'dataset_size': len(df),
        'train_size': len(X_train),
        'test_size': len(X_test),
        'cv_score_mean': float(cv_scores.mean()),
        'cv_score_std': float(cv_scores.std()),
        'test_mae': float(results['mae']),
        'test_r2': float(results['r2']),
        'test_relative_error': float(results['relative_error'])
    }
    
    with open('../models/training_results.json', 'w') as f:
        json.dump(results_summary, f, indent=2)
    
    print("\n✅ Training completed successfully!")
    print(f"📊 Model performance:")
    print(f"   • R² Score: {results['r2']:.3f}")
    
    # Display MAE with appropriate currency
    if 'price_in_USD' in df.columns:
        print(f"   • MAE: ${results['mae']:,.0f}")
    else:
        print(f"   • MAE: {results['mae']:,.0f}€")
    
    print(f"   • Relative Error: {results['relative_error']:.1f}%")
    
    return ai, results

if __name__ == "__main__":
    train_model()
