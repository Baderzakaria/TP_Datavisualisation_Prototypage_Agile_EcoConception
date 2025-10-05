#!/usr/bin/env python3
"""
Real Estate Data Generator
Generates realistic French real estate data for TP 5
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_real_estate_data(n_samples=10000):
    """Generate realistic French real estate data"""
    np.random.seed(42)
    random.seed(42)
    
    # Paris districts with realistic scores
    districts = [
        'Paris 1er', 'Paris 2e', 'Paris 3e', 'Paris 4e', 'Paris 5e',
        'Paris 6e', 'Paris 7e', 'Paris 8e', 'Paris 9e', 'Paris 10e',
        'Paris 11e', 'Paris 12e', 'Paris 13e', 'Paris 14e', 'Paris 15e',
        'Paris 16e', 'Paris 17e', 'Paris 18e', 'Paris 19e', 'Paris 20e'
    ]
    
    # Generate data
    data = []
    
    for i in range(n_samples):
        # Basic characteristics
        surface = max(15, np.random.normal(65, 25))
        rooms = max(1, int(np.random.normal(3, 1.5)))
        bedrooms = max(1, min(rooms, int(np.random.normal(2, 1))))
        bathrooms = max(1, min(bedrooms + 1, int(np.random.normal(1.5, 0.5))))
        
        # Additional features
        floor = np.random.randint(0, 8)
        elevator = 1 if floor > 3 else np.random.choice([0, 1], p=[0.7, 0.3])
        parking = np.random.choice([0, 1], p=[0.6, 0.4])
        balcony = np.random.choice([0, 1], p=[0.4, 0.6])
        terrace = np.random.choice([0, 1], p=[0.8, 0.2])
        garden = np.random.choice([0, 1], p=[0.9, 0.1])
        pool = np.random.choice([0, 1], p=[0.95, 0.05])
        garage = np.random.choice([0, 1], p=[0.7, 0.3])
        
        # Location
        district = np.random.choice(districts)
        
        # Age
        year_built = np.random.randint(1850, 2024)
        renovation_year = year_built + np.random.randint(0, 30) if np.random.random() > 0.3 else year_built
        
        # Geographic scores (realistic for Paris)
        district_scores = {
            'Paris 1er': 9.5, 'Paris 2e': 9.3, 'Paris 3e': 8.8, 'Paris 4e': 9.0,
            'Paris 5e': 8.9, 'Paris 6e': 9.2, 'Paris 7e': 9.1, 'Paris 8e': 9.4,
            'Paris 9e': 8.7, 'Paris 10e': 7.5, 'Paris 11e': 8.2, 'Paris 12e': 7.8,
            'Paris 13e': 7.2, 'Paris 14e': 8.0, 'Paris 15e': 8.5, 'Paris 16e': 9.0,
            'Paris 17e': 8.3, 'Paris 18e': 7.0, 'Paris 19e': 6.8, 'Paris 20e': 6.5
        }
        
        transport_score = np.random.normal(8.0, 1.0)
        school_score = np.random.normal(8.0, 1.0)
        commerce_score = np.random.normal(8.0, 1.0)
        
        # Calculate realistic price
        base_price = surface * 10000  # Base price per m²
        
        # District multiplier
        district_multiplier = district_scores[district] / 8.0
        
        # Feature bonuses
        feature_bonus = (
            elevator * 30000 +
            parking * 20000 +
            balcony * 15000 +
            terrace * 25000 +
            garden * 40000 +
            pool * 80000 +
            garage * 15000
        )
        
        # Age factor
        age_factor = max(0.5, 1.0 - (2024 - renovation_year) / 100)
        
        # Calculate final price
        price = (base_price * district_multiplier + feature_bonus) * age_factor
        
        # Add some noise
        price *= np.random.normal(1.0, 0.1)
        price = max(50000, price)  # Minimum price
        
        data.append({
            'surface': round(surface, 1),
            'rooms': rooms,
            'bedrooms': bedrooms,
            'bathrooms': bathrooms,
            'floor': floor,
            'elevator': elevator,
            'parking': parking,
            'balcony': balcony,
            'terrace': terrace,
            'garden': garden,
            'pool': pool,
            'garage': garage,
            'district': district,
            'year_built': year_built,
            'renovation_year': renovation_year,
            'district_score': district_scores[district],
            'transport_score': round(transport_score, 1),
            'school_score': round(school_score, 1),
            'commerce_score': round(commerce_score, 1),
            'price': round(price, 0)
        })
    
    return pd.DataFrame(data)

def main():
    """Generate and save dataset"""
    print("🏠 Generating Real Estate Dataset...")
    
    # Generate data
    df = generate_real_estate_data(15000)
    
    # Save to CSV
    df.to_csv('real_estate_dataset.csv', index=False)
    
    print(f"✅ Dataset generated: {len(df)} properties")
    print(f"💰 Price range: {df['price'].min():,.0f}€ - {df['price'].max():,.0f}€")
    print(f"📊 Average price: {df['price'].mean():,.0f}€")
    print(f"🏘️ Districts: {df['district'].nunique()}")
    
    # Show sample
    print("\n📋 Sample data:")
    print(df.head())

if __name__ == "__main__":
    main()
