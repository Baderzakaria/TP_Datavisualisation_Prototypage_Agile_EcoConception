#!/usr/bin/env python3
"""
FastAPI application for Real Estate AI
TP 5 - Production API
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import os
import sys
import pandas as pd
import numpy as np
from datetime import datetime

# Add the technical_implementation directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../technical_implementation'))

from smartprice_ai import SmartPriceAI

app = FastAPI(
    title="Real Estate AI API",
    description="API for real estate price prediction",
    version="1.0.0"
)

# Load model
model_path = 'real_estate_model.pkl'
ai = None

if os.path.exists(model_path):
    ai = SmartPriceAI()
    ai.load_model(model_path)
    print("✅ Model loaded successfully")
else:
    print("❌ Model not found. Please train the model first.")

class PropertyInput(BaseModel):
    surface: float
    rooms: int
    bedrooms: int
    bathrooms: int
    floor: int = 0
    elevator: int = 0
    parking: int = 0
    balcony: int = 0
    terrace: int = 0
    garden: int = 0
    pool: int = 0
    garage: int = 0
    district: str
    year_built: int
    renovation_year: int = None

class PredictionResponse(BaseModel):
    predicted_price: float
    confidence: float
    price_per_sqm: float
    prediction_date: str

@app.get("/")
async def root():
    return {
        "message": "Real Estate AI API",
        "version": "1.0.0",
        "status": "active"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "model_loaded": ai is not None,
        "timestamp": datetime.now().isoformat()
    }

@app.post("/predict", response_model=PredictionResponse)
async def predict_price(property_data: PropertyInput):
    if ai is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    try:
        # Prepare input data
        input_data = {
            'surface': property_data.surface,
            'rooms': property_data.rooms,
            'bedrooms': property_data.bedrooms,
            'bathrooms': property_data.bathrooms,
            'floor': property_data.floor,
            'elevator': property_data.elevator,
            'parking': property_data.parking,
            'balcony': property_data.balcony,
            'terrace': property_data.terrace,
            'garden': property_data.garden,
            'pool': property_data.pool,
            'garage': property_data.garage,
            'district': property_data.district,
            'year_built': property_data.year_built,
            'renovation_year': property_data.renovation_year or property_data.year_built
        }
        
        # Create DataFrame
        df = pd.DataFrame([input_data])
        
        # Add district score
        df['district_score'] = df['district'].map(ai.district_scores).fillna(7.0)
        
        # Add geographic scores (simplified)
        df['transport_score'] = 8.0
        df['school_score'] = 8.0
        df['commerce_score'] = 8.0
        
        # Prepare features
        X = df[ai.feature_columns]
        
        # Make prediction
        predicted_price = ai.predict(X)[0]
        price_per_sqm = predicted_price / property_data.surface
        
        # Calculate confidence (simplified)
        confidence = min(0.95, max(0.7, 1.0 - abs(property_data.surface - 60) / 100))
        
        return PredictionResponse(
            predicted_price=float(predicted_price),
            confidence=float(confidence),
            price_per_sqm=float(price_per_sqm),
            prediction_date=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction error: {str(e)}")

@app.get("/model/info")
async def model_info():
    if ai is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    feature_importance = ai.get_feature_importance()
    
    return {
        "model_type": "GradientBoostingRegressor",
        "features": ai.feature_columns,
        "feature_importance": dict(feature_importance[:10]),
        "districts_supported": list(ai.district_scores.keys())
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
