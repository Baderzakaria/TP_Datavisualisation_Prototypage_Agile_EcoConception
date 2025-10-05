#!/usr/bin/env python3
"""
Data Validation Tests for Real Estate AI
TP 5 - Data Quality Assurance
"""

import pytest
import pandas as pd
import numpy as np
import os
import sys

# Add the technical_implementation directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../technical_implementation'))

from smartprice_ai import SmartPriceAI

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
    
    def test_data_ranges(self):
        """Test data ranges are realistic"""
        ai = SmartPriceAI()
        df = ai.create_sample_data(1000)
        
        # Surface should be realistic
        assert df['surface'].min() >= 15  # Minimum apartment size
        assert df['surface'].max() <= 500  # Maximum reasonable size
        
        # Rooms should be realistic
        assert df['rooms'].min() >= 1
        assert df['rooms'].max() <= 10
        
        # Year should be realistic
        assert df['year_built'].min() >= 1800
        assert df['year_built'].max() <= 2024
    
    def test_data_consistency(self):
        """Test data consistency"""
        ai = SmartPriceAI()
        df = ai.create_sample_data(1000)
        
        # Renovation year should be >= year built
        assert (df['renovation_year'] >= df['year_built']).all()
        
        # Bedrooms should be <= rooms
        assert (df['bedrooms'] <= df['rooms']).all()
        
        # Bathrooms should be reasonable
        assert (df['bathrooms'] >= 1).all()
        assert (df['bathrooms'] <= df['bedrooms'] + 2).all()

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
