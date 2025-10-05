#!/usr/bin/env python3
"""
Test script for Real Estate AI system
TP 5 - System Validation
"""

import os
import sys
import pandas as pd
import numpy as np

# Add the technical_implementation directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'technical_implementation'))

def test_data_generation():
    """Test data generation"""
    print("🧪 Testing Data Generation...")
    
    try:
        from smartprice_ai import SmartPriceAI
        ai = SmartPriceAI()
        df = ai.create_sample_data(100)
        
        print(f"✅ Data generated: {len(df)} properties")
        print(f"💰 Price range: {df['price'].min():,.0f}€ - {df['price'].max():,.0f}€")
        print(f"📊 Average price: {df['price'].mean():,.0f}€")
        
        return True
    except Exception as e:
        print(f"❌ Data generation failed: {e}")
        return False

def test_model_training():
    """Test model training"""
    print("\n🧪 Testing Model Training...")
    
    try:
        from smartprice_ai import SmartPriceAI
        ai = SmartPriceAI()
        df = ai.create_sample_data(500)
        X, y = ai.preprocess_data(df)
        
        cv_scores = ai.train(X, y)
        results = ai.evaluate(X, y)
        
        print(f"✅ Model trained successfully")
        print(f"📊 R² Score: {results['r2']:.3f}")
        print(f"📊 MAE: {results['mae']:,.0f}€")
        print(f"📊 Relative Error: {results['relative_error']:.1f}%")
        
        return True
    except Exception as e:
        print(f"❌ Model training failed: {e}")
        return False

def test_prediction():
    """Test prediction functionality"""
    print("\n🧪 Testing Prediction...")
    
    try:
        from smartprice_ai import SmartPriceAI
        ai = SmartPriceAI()
        df = ai.create_sample_data(100)
        X, y = ai.preprocess_data(df)
        
        ai.train(X, y)
        
        # Test prediction
        sample = X.iloc[0:1]
        prediction = ai.predict(sample)[0]
        
        print(f"✅ Prediction successful: {prediction:,.0f}€")
        
        return True
    except Exception as e:
        print(f"❌ Prediction failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🏠 Real Estate AI - System Validation")
    print("=" * 50)
    
    tests = [
        test_data_generation,
        test_model_training,
        test_prediction
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"🎯 Tests passed: {passed}/{total}")
    
    if passed == total:
        print("✅ All tests passed! System is ready.")
    else:
        print("❌ Some tests failed. Check the errors above.")

if __name__ == "__main__":
    main()
