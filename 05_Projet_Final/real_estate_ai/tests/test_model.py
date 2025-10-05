#!/usr/bin/env python3
"""
Tests for Real Estate AI
TP 5 - Comprehensive Testing Suite
"""

import pytest
import pandas as pd
import numpy as np
import os
import sys
from unittest.mock import patch

# Add the technical_implementation directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../technical_implementation'))

from smartprice_ai import SmartPriceAI

class TestSmartPriceAI:
    def setup_method(self):
        """Setup for each test"""
        self.ai = SmartPriceAI()
    
    def test_model_initialization(self):
        """Test model initialization"""
        assert self.ai.model is not None
        assert self.ai.scaler is not None
        assert len(self.ai.feature_columns) == 18
    
    def test_sample_data_generation(self):
        """Test sample data generation"""
        df = self.ai.create_sample_data(100)
        
        assert len(df) == 100
        assert 'price' in df.columns
        assert 'surface' in df.columns
        assert df['price'].min() > 0
        assert df['surface'].min() > 0
    
    def test_data_preprocessing(self):
        """Test data preprocessing"""
        df = self.ai.create_sample_data(100)
        X, y = self.ai.preprocess_data(df)
        
        assert X.shape[0] == 100
        assert X.shape[1] == 18
        assert y.shape[0] == 100
        assert 'age_property' in X.columns
    
    def test_model_training(self):
        """Test model training"""
        df = self.ai.create_sample_data(500)
        X, y = self.ai.preprocess_data(df)
        
        cv_scores = self.ai.train(X, y)
        
        assert len(cv_scores) == 5
        assert cv_scores.mean() > 0.5  # Should have reasonable performance
    
    def test_prediction(self):
        """Test prediction functionality"""
        df = self.ai.create_sample_data(100)
        X, y = self.ai.preprocess_data(df)
        
        # Train model
        self.ai.train(X, y)
        
        # Test prediction
        sample = X.iloc[0:1]
        prediction = self.ai.predict(sample)
        
        assert len(prediction) == 1
        assert prediction[0] > 0
    
    def test_feature_importance(self):
        """Test feature importance calculation"""
        df = self.ai.create_sample_data(100)
        X, y = self.ai.preprocess_data(df)
        
        self.ai.train(X, y)
        importance = self.ai.get_feature_importance()
        
        assert len(importance) == 18
        assert all(isinstance(imp[1], float) for imp in importance)
    
    def test_model_save_load(self):
        """Test model saving and loading"""
        df = self.ai.create_sample_data(100)
        X, y = self.ai.preprocess_data(df)
        
        # Train and save
        self.ai.train(X, y)
        self.ai.save_model('test_model.pkl')
        
        # Load in new instance
        new_ai = SmartPriceAI()
        new_ai.load_model('test_model.pkl')
        
        # Test prediction consistency
        sample = X.iloc[0:1]
        pred1 = self.ai.predict(sample)[0]
        pred2 = new_ai.predict(sample)[0]
        
        assert abs(pred1 - pred2) < 1e-6  # Should be identical
        
        # Cleanup
        os.remove('test_model.pkl')

class TestDataValidation:
    def test_data_quality(self):
        """Test data quality checks"""
        ai = SmartPriceAI()
        df = ai.create_sample_data(1000)
        
        # Check for missing values
        assert df.isnull().sum().sum() == 0
        
        # Check price range
        assert df['price'].min() > 0
        assert df['price'].max() < 10000000  # Reasonable upper bound
        
        # Check surface range
        assert df['surface'].min() > 0
        assert df['surface'].max() < 1000  # Reasonable upper bound
        
        # Check rooms logic
        assert (df['bedrooms'] <= df['rooms']).all()
        assert (df['bathrooms'] <= df['bedrooms'] + 1).all()

class TestPerformance:
    def test_model_performance(self):
        """Test model performance metrics"""
        ai = SmartPriceAI()
        df = ai.create_sample_data(1000)
        X, y = ai.preprocess_data(df)
        
        # Split data
        from sklearn.model_selection import train_test_split
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train model
        ai.train(X_train, y_train)
        
        # Evaluate
        results = ai.evaluate(X_test, y_test)
        
        # Check performance thresholds
        assert results['r2'] > 0.8  # Good R² score
        assert results['relative_error'] < 20  # Less than 20% relative error

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
