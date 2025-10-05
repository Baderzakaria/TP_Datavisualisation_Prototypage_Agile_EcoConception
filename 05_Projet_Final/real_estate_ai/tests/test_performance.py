#!/usr/bin/env python3
"""
Performance Tests for Real Estate AI
TP 5 - Performance Validation
"""

import pytest
import pandas as pd
import numpy as np
import os
import sys
from sklearn.model_selection import train_test_split

# Add the technical_implementation directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../technical_implementation'))

from smartprice_ai import SmartPriceAI

class TestPerformance:
    def test_model_performance(self):
        """Test model performance metrics"""
        ai = SmartPriceAI()
        df = ai.create_sample_data(1000)
        X, y = ai.preprocess_data(df)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train model
        ai.train(X_train, y_train)
        
        # Evaluate
        results = ai.evaluate(X_test, y_test)
        
        # Check performance thresholds
        assert results['r2'] > 0.8  # Good R² score
        assert results['relative_error'] < 20  # Less than 20% relative error
        assert results['mae'] < 100000  # MAE less than 100k€
    
    def test_model_robustness(self):
        """Test model robustness with different data sizes"""
        ai = SmartPriceAI()
        
        # Test with different dataset sizes
        for size in [100, 500, 1000]:
            df = ai.create_sample_data(size)
            X, y = ai.preprocess_data(df)
            
            # Train model
            cv_scores = ai.train(X, y)
            
            # Should have reasonable performance
            assert cv_scores.mean() > 0.5
    
    def test_model_files_exist(self):
        """Test that model files are created properly"""
        ai = SmartPriceAI()
        df = ai.create_sample_data(100)
        X, y = ai.preprocess_data(df)
        
        # Train and save
        ai.train(X, y)
        ai.save_model('test_performance_model.pkl')
        
        # Check file exists
        assert os.path.exists('test_performance_model.pkl')
        
        # Cleanup
        os.remove('test_performance_model.pkl')

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
