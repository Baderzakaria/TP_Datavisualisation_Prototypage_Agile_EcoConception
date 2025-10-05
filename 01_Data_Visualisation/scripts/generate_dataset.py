import pandas as pd
import numpy as np
import random
from datetime import datetime

# Configuration de la graine pour la reproductibilité
np.random.seed(42)
random.seed(42)

# Génération d'un dataset d'ordinateurs
n_samples = 1000

# Marques d'ordinateurs
brands = ['Apple', 'Dell', 'HP', 'Lenovo', 'Asus', 'Acer', 'MSI', 'Samsung']
brand_premium = {'Apple': 1.5, 'Dell': 1.2, 'HP': 1.0, 'Lenovo': 1.1, 'Asus': 1.0, 'Acer': 0.8, 'MSI': 1.3, 'Samsung': 1.1}

# Processeurs
processors = ['Intel i3', 'Intel i5', 'Intel i7', 'Intel i9', 'AMD Ryzen 3', 'AMD Ryzen 5', 'AMD Ryzen 7', 'AMD Ryzen 9']
processor_scores = {'Intel i3': 3, 'Intel i5': 5, 'Intel i7': 7, 'Intel i9': 9, 
                   'AMD Ryzen 3': 3, 'AMD Ryzen 5': 5, 'AMD Ryzen 7': 7, 'AMD Ryzen 9': 9}

# Types de stockage
storage_types = ['HDD', 'SSD', 'NVMe SSD']
storage_type_multiplier = {'HDD': 1.0, 'SSD': 1.5, 'NVMe SSD': 2.0}

# Génération des données
data = []

for i in range(n_samples):
    brand = random.choice(brands)
    processor = random.choice(processors)
    storage_type = random.choice(storage_types)
    
    # RAM en GB
    ram = random.choice([4, 8, 16, 32, 64])
    
    # Stockage en GB
    storage_size = random.choice([256, 512, 1024, 2048])
    
    # Taille d'écran en pouces
    screen_size = random.uniform(13, 17)
    
    # Année de sortie
    year = random.randint(2020, 2024)
    
    # Calcul du prix de base
    base_price = 500
    
    # Facteurs influençant le prix
    price_multiplier = (
        brand_premium[brand] * 
        (processor_scores[processor] / 5) * 
        storage_type_multiplier[storage_type] * 
        (ram / 8) * 
        (storage_size / 512) * 
        (screen_size / 15) * 
        ((year - 2020) / 4 + 0.5)
    )
    
    price = base_price * price_multiplier
    
    # Ajout de bruit aléatoire
    price += random.uniform(-100, 200)
    price = max(price, 200)  # Prix minimum
    
    # Valeurs manquantes aléatoires (5% des données)
    if random.random() < 0.05:
        ram = None
    if random.random() < 0.03:
        storage_size = None
    if random.random() < 0.02:
        screen_size = None
    
    data.append({
        'brand': brand,
        'processor': processor,
        'ram_gb': ram,
        'storage_type': storage_type,
        'storage_size_gb': storage_size,
        'screen_size_inches': screen_size,
        'year': year,
        'price_usd': round(price, 2)
    })

# Création du DataFrame
df = pd.DataFrame(data)

# Sauvegarde du dataset
df.to_csv('data/raw/computers_dataset.csv', index=False)

print(f"Dataset généré avec {len(df)} échantillons")
print(f"Colonnes: {list(df.columns)}")
print(f"\nPremières lignes:")
print(df.head())
print(f"\nInformations sur le dataset:")
print(df.info())
print(f"\nStatistiques descriptives:")
print(df.describe())
