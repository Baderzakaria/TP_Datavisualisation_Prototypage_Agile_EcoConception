#!/usr/bin/env python3
"""
Streamlit Dashboard for Real Estate AI
TP 5 - Interactive Interface
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import requests
import json
from datetime import datetime
import os
import sys

# Add the technical_implementation directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../technical_implementation'))

from smartprice_ai import SmartPriceAI

st.set_page_config(
    page_title="Real Estate AI Dashboard",
    page_icon="🏠",
    layout="wide"
)

# Load model for local predictions
@st.cache_resource
def load_model():
    model_path = '../models/real_estate_model.pkl'
    if os.path.exists(model_path):
        ai = SmartPriceAI()
        ai.load_model(model_path)
        return ai
    return None

def main():
    st.title("🏠 Real Estate AI Dashboard")
    st.markdown("---")
    
    # Sidebar
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a page", [
        "Price Prediction", 
        "Model Performance", 
        "Data Analysis",
        "API Testing"
    ])
    
    if page == "Price Prediction":
        show_prediction_page()
    elif page == "Model Performance":
        show_performance_page()
    elif page == "Data Analysis":
        show_analysis_page()
    elif page == "API Testing":
        show_api_testing_page()

def show_prediction_page():
    st.header("💰 Price Prediction")
    
    ai = load_model()
    if ai is None:
        st.error("❌ Model not found. Please train the model first.")
        return
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Property Details")
        
        # Basic information
        surface = st.number_input("Surface (m²)", min_value=10.0, max_value=500.0, value=60.0)
        rooms = st.number_input("Number of rooms", min_value=1, max_value=10, value=3)
        bedrooms = st.number_input("Bedrooms", min_value=1, max_value=rooms, value=2)
        bathrooms = st.number_input("Bathrooms", min_value=1, max_value=5, value=1)
        
        # Additional features
        floor = st.number_input("Floor", min_value=0, max_value=50, value=2)
        elevator = st.checkbox("Elevator")
        parking = st.checkbox("Parking")
        balcony = st.checkbox("Balcony")
        terrace = st.checkbox("Terrace")
        garden = st.checkbox("Garden")
        pool = st.checkbox("Pool")
        garage = st.checkbox("Garage")
        
        # Location and age
        district = st.selectbox("District", list(ai.district_scores.keys()))
        year_built = st.number_input("Year built", min_value=1800, max_value=2024, value=2000)
        renovation_year = st.number_input("Renovation year", min_value=1800, max_value=2024, value=year_built)
    
    with col2:
        st.subheader("Prediction Results")
        
        if st.button("🔮 Predict Price", type="primary"):
            # Prepare input data
            input_data = {
                'surface': surface,
                'rooms': rooms,
                'bedrooms': bedrooms,
                'bathrooms': bathrooms,
                'floor': floor,
                'elevator': 1 if elevator else 0,
                'parking': 1 if parking else 0,
                'balcony': 1 if balcony else 0,
                'terrace': 1 if terrace else 0,
                'garden': 1 if garden else 0,
                'pool': 1 if pool else 0,
                'garage': 1 if garage else 0,
                'district': district,
                'year_built': year_built,
                'renovation_year': renovation_year
            }
            
            # Create DataFrame
            df = pd.DataFrame([input_data])
            df['district_score'] = df['district'].map(ai.district_scores)
            df['transport_score'] = 8.0
            df['school_score'] = 8.0
            df['commerce_score'] = 8.0
            
            # Make prediction
            X = df[ai.feature_columns]
            predicted_price = ai.predict(X)[0]
            price_per_sqm = predicted_price / surface
            
            # Display results
            st.success(f"**Predicted Price: {predicted_price:,.0f}€**")
            st.info(f"**Price per m²: {price_per_sqm:,.0f}€**")
            
            # Confidence estimation
            confidence = min(0.95, max(0.7, 1.0 - abs(surface - 60) / 100))
            st.metric("Confidence", f"{confidence:.1%}")
            
            # Price breakdown
            st.subheader("Price Breakdown")
            breakdown_data = {
                'Base price (surface)': surface * 10000,
                'Rooms bonus': rooms * 50000,
                'District bonus': ai.district_scores[district] * 20000,
                'Features bonus': sum([
                    30000 if elevator else 0,
                    20000 if parking else 0,
                    15000 if balcony else 0,
                    25000 if terrace else 0,
                    40000 if garden else 0,
                    80000 if pool else 0,
                    15000 if garage else 0
                ])
            }
            
            breakdown_df = pd.DataFrame(list(breakdown_data.items()), columns=['Component', 'Amount (€)'])
            st.dataframe(breakdown_df, use_container_width=True)

def show_performance_page():
    st.header("📊 Model Performance")
    
    # Load training results
    results_path = '../models/training_results.json'
    if os.path.exists(results_path):
        with open(results_path, 'r') as f:
            results = json.load(f)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("R² Score", f"{results['test_r2']:.3f}")
        
        with col2:
            st.metric("MAE", f"{results['test_mae']:,.0f}€")
        
        with col3:
            st.metric("Relative Error", f"{results['test_relative_error']:.1f}%")
        
        with col4:
            st.metric("CV Score", f"{results['cv_score_mean']:.3f}")
        
        # Performance visualization
        st.subheader("Performance Metrics")
        
        metrics_data = {
            'Metric': ['R² Score', 'MAE (€)', 'Relative Error (%)', 'CV Score'],
            'Value': [results['test_r2'], results['test_mae'], results['test_relative_error'], results['cv_score_mean']]
        }
        
        fig = px.bar(
            pd.DataFrame(metrics_data), 
            x='Metric', 
            y='Value',
            title="Model Performance Metrics"
        )
        st.plotly_chart(fig, use_container_width=True)
        
    else:
        st.warning("No training results found. Please train the model first.")

def show_analysis_page():
    st.header("📈 Data Analysis")
    
    # Load dataset
    data_path = '../data/real_estate_dataset.csv'
    if os.path.exists(data_path):
        df = pd.read_csv(data_path)
        
        st.subheader("Dataset Overview")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Properties", len(df))
        
        with col2:
            st.metric("Average Price", f"{df['price'].mean():,.0f}€")
        
        with col3:
            st.metric("Average Surface", f"{df['surface'].mean():.0f}m²")
        
        # Price distribution
        st.subheader("Price Distribution")
        fig = px.histogram(df, x='price', nbins=50, title="Price Distribution")
        st.plotly_chart(fig, use_container_width=True)
        
        # Surface vs Price
        st.subheader("Surface vs Price")
        fig = px.scatter(df.sample(1000), x='surface', y='price', title="Surface vs Price")
        st.plotly_chart(fig, use_container_width=True)
        
        # District analysis
        st.subheader("Price by District")
        district_prices = df.groupby('district')['price'].mean().sort_values(ascending=False)
        fig = px.bar(x=district_prices.index, y=district_prices.values, title="Average Price by District")
        fig.update_xaxis(tickangle=45)
        st.plotly_chart(fig, use_container_width=True)
        
    else:
        st.warning("No dataset found. Please generate data first.")

def show_api_testing_page():
    st.header("🔌 API Testing")
    
    st.subheader("Test API Endpoints")
    
    # API URL
    api_url = st.text_input("API URL", "http://localhost:8000")
    
    if st.button("Test Health Endpoint"):
        try:
            response = requests.get(f"{api_url}/health")
            if response.status_code == 200:
                st.success("✅ API is healthy")
                st.json(response.json())
            else:
                st.error(f"❌ API error: {response.status_code}")
        except Exception as e:
            st.error(f"❌ Connection error: {str(e)}")
    
    if st.button("Test Prediction Endpoint"):
        # Sample property data
        sample_data = {
            "surface": 60.0,
            "rooms": 3,
            "bedrooms": 2,
            "bathrooms": 1,
            "floor": 2,
            "elevator": 1,
            "parking": 0,
            "balcony": 1,
            "terrace": 0,
            "garden": 0,
            "pool": 0,
            "garage": 0,
            "district": "Paris 1er",
            "year_built": 2000,
            "renovation_year": 2010
        }
        
        try:
            response = requests.post(f"{api_url}/predict", json=sample_data)
            if response.status_code == 200:
                st.success("✅ Prediction successful")
                st.json(response.json())
            else:
                st.error(f"❌ Prediction error: {response.status_code}")
        except Exception as e:
            st.error(f"❌ Connection error: {str(e)}")

if __name__ == "__main__":
    main()
