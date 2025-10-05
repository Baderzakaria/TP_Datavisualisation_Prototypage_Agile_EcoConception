#!/usr/bin/env python3
"""
Comprehensive Test Suite for SmartPrice AI
TP 5 - Unit Tests, Integration Tests, and Performance Tests
"""

import unittest
import pandas as pd
import numpy as np
import os
import sys
import json
import tempfile
import shutil
from unittest.mock import patch, MagicMock
import requests
from datetime import datetime

# Add the technical_implementation directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../technical_implementation'))
sys.path.append(os.path.join(os.path.dirname(__file__), '../mlops'))

from smartprice_ai import SmartPriceAI
from pipeline import MLOpsPipeline

class TestSmartPriceAI(unittest.TestCase):
    """Unit tests for SmartPriceAI class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.ai = SmartPriceAI()
        self.sample_data = self.create_sample_data()
    
    def create_sample_data(self):
        """Create sample data for testing"""
        return pd.DataFrame({
            'apartment_total_area': [100, 150, 200],
            'apartment_rooms': [3, 4, 5],
            'apartment_bedrooms': [2, 3, 4],
            'apartment_bathrooms': [2, 2, 3],
            'apartment_floor': [2, 3, 4],
            'building_total_floors': [5, 8, 10],
            'building_construction_year': [2010, 2015, 2020],
            'country': ['France', 'Germany', 'Spain'],
            'location': ['Paris', 'Berlin', 'Madrid'],
            'price_in_USD': [300000, 450000, 600000]
        })
    
    def test_model_initialization(self):
        """Test model initialization"""
        self.assertIsNotNone(self.ai.model)
        self.assertIsNotNone(self.ai.scaler)
        self.assertIsInstance(self.ai.feature_columns, list)
        self.assertGreater(len(self.ai.feature_columns), 0)
    
    def test_create_sample_data(self):
        """Test sample data creation"""
        data = self.ai.create_sample_data(100)
        
        self.assertEqual(len(data), 100)
        self.assertIn('price', data.columns)
        self.assertIn('surface', data.columns)
        self.assertTrue(all(data['price'] > 0))
        self.assertTrue(all(data['surface'] > 0))
    
    def test_preprocess_world_data(self):
        """Test world data preprocessing"""
        X, y, df_processed = self.ai.preprocess_world_data(self.sample_data)
        
        self.assertEqual(len(X), len(y))
        self.assertGreater(len(X.columns), 0)
        self.assertTrue(all(y > 0))
        self.assertIn('apartment_total_area', X.columns)
    
    def test_preprocess_local_data(self):
        """Test local data preprocessing"""
        local_data = self.ai.create_sample_data(100)
        X, y = self.ai.preprocess_local_data(local_data)
        
        self.assertEqual(len(X), len(y))
        self.assertGreater(len(X.columns), 0)
        self.assertTrue(all(y > 0))
    
    def test_preprocess_data_auto_detection(self):
        """Test automatic data type detection"""
        # Test world data detection
        X, y, df_processed = self.ai.preprocess_data(self.sample_data)
        self.assertEqual(len(X), len(y))
        
        # Test local data detection
        local_data = self.ai.create_sample_data(100)
        X, y = self.ai.preprocess_data(local_data)
        self.assertEqual(len(X), len(y))
    
    def test_train_model(self):
        """Test model training"""
        X, y, _ = self.ai.preprocess_world_data(self.sample_data)
        cv_scores = self.ai.train(X, y)
        
        self.assertIsNotNone(cv_scores)
        self.assertEqual(len(cv_scores), 5)  # 5-fold CV
        self.assertTrue(all(cv_scores > 0))
    
    def test_predict(self):
        """Test model prediction"""
        X, y, _ = self.ai.preprocess_world_data(self.sample_data)
        self.ai.train(X, y)
        
        predictions = self.ai.predict(X.iloc[:2])
        self.assertEqual(len(predictions), 2)
        self.assertTrue(all(predictions > 0))
    
    def test_evaluate(self):
        """Test model evaluation"""
        X, y, _ = self.ai.preprocess_world_data(self.sample_data)
        X_train, X_test, y_train, y_test = self.ai.train_test_split(X, y)
        
        self.ai.train(X_train, y_train)
        results = self.ai.evaluate(X_test, y_test)
        
        self.assertIn('mae', results)
        self.assertIn('r2', results)
        self.assertIn('relative_error', results)
        self.assertGreater(results['r2'], 0)
    
    def test_get_feature_importance(self):
        """Test feature importance extraction"""
        X, y, _ = self.ai.preprocess_world_data(self.sample_data)
        self.ai.train(X, y)
        
        importance = self.ai.get_feature_importance()
        self.assertIsInstance(importance, list)
        self.assertGreater(len(importance), 0)
    
    def test_save_and_load_model(self):
        """Test model saving and loading"""
        with tempfile.TemporaryDirectory() as temp_dir:
            model_path = os.path.join(temp_dir, 'test_model.pkl')
            
            # Train and save model
            X, y, _ = self.ai.preprocess_world_data(self.sample_data)
            self.ai.train(X, y)
            self.ai.save_model(model_path)
            
            # Load model
            new_ai = SmartPriceAI()
            new_ai.load_model(model_path)
            
            # Test predictions are similar
            predictions_original = self.ai.predict(X.iloc[:2])
            predictions_loaded = new_ai.predict(X.iloc[:2])
            
            np.testing.assert_array_almost_equal(predictions_original, predictions_loaded, decimal=2)

class TestMLOpsPipeline(unittest.TestCase):
    """Integration tests for MLOps Pipeline"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.temp_dir = tempfile.mkdtemp()
        self.config = {
            "data_path": os.path.join(self.temp_dir, "test_data.csv"),
            "model_path": os.path.join(self.temp_dir, "models"),
            "experiment_name": "test_experiment",
            "performance_threshold": 0.8,
            "retrain_frequency": "daily",
            "monitoring_enabled": True,
            "auto_deploy": True
        }
        
        # Create test data
        self.create_test_data()
        
        # Initialize pipeline
        self.pipeline = MLOpsPipeline()
        self.pipeline.config = self.config
    
    def tearDown(self):
        """Clean up test fixtures"""
        shutil.rmtree(self.temp_dir)
    
    def create_test_data(self):
        """Create test data file"""
        data = pd.DataFrame({
            'apartment_total_area': np.random.uniform(50, 300, 1000),
            'apartment_rooms': np.random.randint(1, 6, 1000),
            'apartment_bedrooms': np.random.randint(1, 5, 1000),
            'apartment_bathrooms': np.random.randint(1, 4, 1000),
            'apartment_floor': np.random.randint(1, 20, 1000),
            'building_total_floors': np.random.randint(3, 30, 1000),
            'building_construction_year': np.random.randint(1950, 2024, 1000),
            'country': np.random.choice(['France', 'Germany', 'Spain'], 1000),
            'location': np.random.choice(['Paris', 'Berlin', 'Madrid'], 1000),
            'price_in_USD': np.random.uniform(100000, 1000000, 1000)
        })
        
        data.to_csv(self.config["data_path"], index=False)
    
    def test_config_loading(self):
        """Test configuration loading"""
        config_path = os.path.join(self.temp_dir, "test_config.json")
        with open(config_path, 'w') as f:
            json.dump(self.config, f)
        
        pipeline = MLOpsPipeline(config_path)
        self.assertEqual(pipeline.config["data_path"], self.config["data_path"])
    
    def test_data_freshness_check(self):
        """Test data freshness checking"""
        # Test fresh data
        is_fresh = self.pipeline.check_data_freshness()
        self.assertTrue(is_fresh)
        
        # Test old data (mock file modification time)
        with patch('os.path.getmtime', return_value=0):
            is_fresh = self.pipeline.check_data_freshness()
            self.assertFalse(is_fresh)
    
    def test_load_and_preprocess_data(self):
        """Test data loading and preprocessing"""
        X, y, df_processed = self.pipeline.load_and_preprocess_data()
        
        self.assertIsInstance(X, pd.DataFrame)
        self.assertIsInstance(y, pd.Series)
        self.assertIsInstance(df_processed, pd.DataFrame)
        self.assertEqual(len(X), len(y))
        self.assertGreater(len(X.columns), 0)
    
    def test_train_model(self):
        """Test model training in pipeline"""
        X, y, _ = self.pipeline.load_and_preprocess_data()
        model, metrics = self.pipeline.train_model(X, y)
        
        self.assertIsInstance(model, SmartPriceAI)
        self.assertIsInstance(metrics, dict)
        self.assertIn('r2_score', metrics)
        self.assertIn('mae', metrics)
        self.assertGreater(metrics['r2_score'], 0)
    
    def test_model_performance_evaluation(self):
        """Test model performance evaluation"""
        # Test acceptable performance
        good_metrics = {'r2_score': 0.9, 'mae': 30000}
        is_good = self.pipeline.evaluate_model_performance(good_metrics)
        self.assertTrue(is_good)
        
        # Test poor performance
        poor_metrics = {'r2_score': 0.5, 'mae': 100000}
        is_poor = self.pipeline.evaluate_model_performance(poor_metrics)
        self.assertFalse(is_poor)
    
    def test_model_saving(self):
        """Test model saving"""
        X, y, _ = self.pipeline.load_and_preprocess_data()
        model, metrics = self.pipeline.train_model(X, y)
        
        model_path = self.pipeline.save_model(model, metrics)
        
        self.assertTrue(os.path.exists(model_path))
        self.assertTrue(os.path.exists(model_path.replace('.pkl', '_metadata.json')))
    
    @patch('requests.post')
    def test_deployment_notification(self, mock_post):
        """Test deployment notification"""
        mock_post.return_value.status_code = 200
        
        self.pipeline.config["notification_webhook"] = "http://test-webhook.com"
        self.pipeline.send_deployment_notification("test_model.pkl")
        
        mock_post.assert_called_once()
    
    def test_model_monitoring(self):
        """Test model performance monitoring"""
        # First train and save a model
        X, y, _ = self.pipeline.load_and_preprocess_data()
        model, metrics = self.pipeline.train_model(X, y)
        model_path = self.pipeline.save_model(model, metrics)
        
        # Deploy model
        self.pipeline.deploy_model(model_path)
        
        # Monitor performance
        performance = self.pipeline.monitor_model_performance()
        
        self.assertIsInstance(performance, dict)
        if performance:  # If monitoring succeeded
            self.assertIn('r2_score', performance)
            self.assertIn('mae', performance)
    
    def test_data_drift_detection(self):
        """Test data drift detection"""
        # First run to create reference data
        drift_info = self.pipeline.detect_data_drift()
        self.assertIsInstance(drift_info, dict)
        
        # Second run should detect no drift (same data)
        drift_info = self.pipeline.detect_data_drift()
        self.assertIsInstance(drift_info, dict)

class TestPerformanceTests(unittest.TestCase):
    """Performance and load tests"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.ai = SmartPriceAI()
        self.large_dataset = self.create_large_dataset()
    
    def create_large_dataset(self):
        """Create large dataset for performance testing"""
        return pd.DataFrame({
            'apartment_total_area': np.random.uniform(50, 300, 10000),
            'apartment_rooms': np.random.randint(1, 6, 10000),
            'apartment_bedrooms': np.random.randint(1, 5, 10000),
            'apartment_bathrooms': np.random.randint(1, 4, 10000),
            'apartment_floor': np.random.randint(1, 20, 10000),
            'building_total_floors': np.random.randint(3, 30, 10000),
            'building_construction_year': np.random.randint(1950, 2024, 10000),
            'country': np.random.choice(['France', 'Germany', 'Spain', 'Italy'], 10000),
            'location': np.random.choice(['Paris', 'Berlin', 'Madrid', 'Rome'], 10000),
            'price_in_USD': np.random.uniform(100000, 1000000, 10000)
        })
    
    def test_training_performance(self):
        """Test training performance with large dataset"""
        import time
        
        X, y, _ = self.ai.preprocess_world_data(self.large_dataset)
        
        start_time = time.time()
        cv_scores = self.ai.train(X, y)
        training_time = time.time() - start_time
        
        # Training should complete within reasonable time
        self.assertLess(training_time, 300)  # 5 minutes max
        self.assertGreater(cv_scores.mean(), 0.7)  # Reasonable performance
    
    def test_prediction_performance(self):
        """Test prediction performance"""
        import time
        
        X, y, _ = self.ai.preprocess_world_data(self.large_dataset)
        self.ai.train(X, y)
        
        # Test batch prediction performance
        test_size = 1000
        X_test = X.iloc[:test_size]
        
        start_time = time.time()
        predictions = self.ai.predict(X_test)
        prediction_time = time.time() - start_time
        
        # Predictions should be fast
        self.assertLess(prediction_time, 10)  # 10 seconds max for 1000 predictions
        self.assertEqual(len(predictions), test_size)
    
    def test_memory_usage(self):
        """Test memory usage during training"""
        import psutil
        import os
        
        process = psutil.Process(os.getpid())
        memory_before = process.memory_info().rss / 1024 / 1024  # MB
        
        X, y, _ = self.ai.preprocess_world_data(self.large_dataset)
        self.ai.train(X, y)
        
        memory_after = process.memory_info().rss / 1024 / 1024  # MB
        memory_increase = memory_after - memory_before
        
        # Memory increase should be reasonable
        self.assertLess(memory_increase, 1000)  # Less than 1GB increase
    
    def test_model_size(self):
        """Test model file size"""
        with tempfile.TemporaryDirectory() as temp_dir:
            model_path = os.path.join(temp_dir, 'test_model.pkl')
            
            X, y, _ = self.ai.preprocess_world_data(self.large_dataset)
            self.ai.train(X, y)
            self.ai.save_model(model_path)
            
            model_size = os.path.getsize(model_path) / 1024 / 1024  # MB
            
            # Model should be reasonably sized
            self.assertLess(model_size, 100)  # Less than 100MB

class TestAPIIntegration(unittest.TestCase):
    """API integration tests"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.ai = SmartPriceAI()
        self.test_data = pd.DataFrame({
            'apartment_total_area': [100, 150, 200],
            'apartment_rooms': [3, 4, 5],
            'apartment_bedrooms': [2, 3, 4],
            'apartment_bathrooms': [2, 2, 3],
            'apartment_floor': [2, 3, 4],
            'building_total_floors': [5, 8, 10],
            'building_construction_year': [2010, 2015, 2020],
            'country': ['France', 'Germany', 'Spain'],
            'location': ['Paris', 'Berlin', 'Madrid'],
            'price_in_USD': [300000, 450000, 600000]
        })
    
    def test_api_prediction_format(self):
        """Test API prediction format"""
        X, y, _ = self.ai.preprocess_world_data(self.test_data)
        self.ai.train(X, y)
        
        # Test single prediction
        single_prediction = self.ai.predict(X.iloc[:1])
        self.assertIsInstance(single_prediction, np.ndarray)
        self.assertEqual(len(single_prediction), 1)
        
        # Test batch prediction
        batch_predictions = self.ai.predict(X.iloc[:3])
        self.assertIsInstance(batch_predictions, np.ndarray)
        self.assertEqual(len(batch_predictions), 3)
    
    def test_error_handling(self):
        """Test error handling in predictions"""
        # Test with invalid data
        invalid_data = pd.DataFrame({
            'apartment_total_area': [None, -10, 0],
            'apartment_rooms': [None, -1, 0],
            'apartment_bedrooms': [None, -1, 0],
            'apartment_bathrooms': [None, -1, 0],
            'apartment_floor': [None, -1, 0],
            'building_total_floors': [None, -1, 0],
            'building_construction_year': [None, 1800, 2030],
            'country': [None, '', 'Unknown'],
            'location': [None, '', 'Unknown'],
            'price_in_USD': [None, -1000, 0]
        })
        
        # Should handle invalid data gracefully
        try:
            X, y, _ = self.ai.preprocess_world_data(invalid_data)
            self.ai.train(X, y)
            predictions = self.ai.predict(X)
            self.assertTrue(all(predictions > 0))  # Should still give positive predictions
        except Exception as e:
            # If it fails, it should fail gracefully
            self.assertIsInstance(e, (ValueError, KeyError))

def run_performance_benchmark():
    """Run performance benchmark"""
    print("Running Performance Benchmark...")
    
    # Create large dataset
    large_data = pd.DataFrame({
        'apartment_total_area': np.random.uniform(50, 300, 50000),
        'apartment_rooms': np.random.randint(1, 6, 50000),
        'apartment_bedrooms': np.random.randint(1, 5, 50000),
        'apartment_bathrooms': np.random.randint(1, 4, 50000),
        'apartment_floor': np.random.randint(1, 20, 50000),
        'building_total_floors': np.random.randint(3, 30, 50000),
        'building_construction_year': np.random.randint(1950, 2024, 50000),
        'country': np.random.choice(['France', 'Germany', 'Spain', 'Italy', 'UK'], 50000),
        'location': np.random.choice(['Paris', 'Berlin', 'Madrid', 'Rome', 'London'], 50000),
        'price_in_USD': np.random.uniform(100000, 1000000, 50000)
    })
    
    ai = SmartPriceAI()
    
    # Benchmark preprocessing
    import time
    start_time = time.time()
    X, y, _ = ai.preprocess_world_data(large_data)
    preprocessing_time = time.time() - start_time
    
    # Benchmark training
    start_time = time.time()
    cv_scores = ai.train(X, y)
    training_time = time.time() - start_time
    
    # Benchmark prediction
    start_time = time.time()
    predictions = ai.predict(X.iloc[:1000])
    prediction_time = time.time() - start_time
    
    print(f"Preprocessing time: {preprocessing_time:.2f}s")
    print(f"Training time: {training_time:.2f}s")
    print(f"Prediction time (1000 samples): {prediction_time:.2f}s")
    print(f"R² Score: {cv_scores.mean():.3f}")
    print(f"Prediction throughput: {1000/prediction_time:.0f} predictions/second")

if __name__ == '__main__':
    # Run unit tests
    unittest.main(argv=[''], exit=False, verbosity=2)
    
    # Run performance benchmark
    run_performance_benchmark()
