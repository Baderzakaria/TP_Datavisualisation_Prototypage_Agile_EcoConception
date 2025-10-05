#!/usr/bin/env python3
"""
MLOps Pipeline for SmartPrice AI
TP 5 - Automated Training and Deployment
"""

import os
import sys
import pandas as pd
import numpy as np
import joblib
import json
import logging
from datetime import datetime, timedelta
from pathlib import Path
import mlflow
import mlflow.sklearn
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score, mean_squared_error
import requests
import schedule
import time
from typing import Dict, Any, Tuple

# Add the technical_implementation directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../technical_implementation'))

from smartprice_ai import SmartPriceAI

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('mlops.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class MLOpsPipeline:
    """MLOps Pipeline for automated model training and deployment"""
    
    def __init__(self, config_path: str = "mlops_config.json"):
        self.config = self.load_config(config_path)
        self.setup_mlflow()
        self.model_registry = {}
        self.performance_history = []
        
    def load_config(self, config_path: str) -> Dict[str, Any]:
        """Load MLOps configuration"""
        default_config = {
            "data_path": "../data/world_real_estate_data(147k).csv",
            "model_path": "../models/",
            "experiment_name": "smartprice_ai",
            "performance_threshold": 0.85,
            "retrain_frequency": "weekly",
            "monitoring_enabled": True,
            "auto_deploy": True,
            "notification_webhook": None
        }
        
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                config = json.load(f)
                default_config.update(config)
        
        return default_config
    
    def setup_mlflow(self):
        """Setup MLflow tracking"""
        mlflow.set_experiment(self.config["experiment_name"])
        logger.info(f"MLflow experiment set to: {self.config['experiment_name']}")
    
    def check_data_freshness(self) -> bool:
        """Check if data needs to be refreshed"""
        data_path = self.config["data_path"]
        if not os.path.exists(data_path):
            logger.warning(f"Data file not found: {data_path}")
            return False
        
        # Check if data is older than 7 days
        data_age = datetime.now() - datetime.fromtimestamp(os.path.getmtime(data_path))
        if data_age > timedelta(days=7):
            logger.info(f"Data is {data_age.days} days old, refresh recommended")
            return True
        
        logger.info("Data is fresh")
        return False
    
    def load_and_preprocess_data(self) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series]:
        """Load and preprocess data for training"""
        logger.info("Loading and preprocessing data...")
        
        # Load data
        df = pd.read_csv(self.config["data_path"])
        logger.info(f"Loaded {len(df)} properties from {df['country'].nunique()} countries")
        
        # Initialize AI model
        ai = SmartPriceAI()
        
        # Preprocess data
        preprocessing_result = ai.preprocess_data(df)
        
        if len(preprocessing_result) == 3:  # World data
            X, y, df_processed = preprocessing_result
            logger.info(f"Preprocessed data: {len(df_processed)} properties, {X.shape[1]} features")
        else:  # Local data
            X, y = preprocessing_result
            df_processed = df
            logger.info(f"Preprocessed data: {len(df_processed)} properties, {X.shape[1]} features")
        
        return X, y, df_processed
    
    def train_model(self, X: pd.DataFrame, y: pd.Series) -> Tuple[SmartPriceAI, Dict[str, float]]:
        """Train model and return performance metrics"""
        logger.info("Training model...")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Initialize and train model
        ai = SmartPriceAI()
        cv_scores = ai.train(X_train, y_train)
        
        # Evaluate model
        results = ai.evaluate(X_test, y_test)
        
        # Calculate additional metrics
        predictions = ai.predict(X_test)
        mse = mean_squared_error(y_test, predictions)
        rmse = np.sqrt(mse)
        
        metrics = {
            'r2_score': results['r2'],
            'mae': results['mae'],
            'rmse': rmse,
            'relative_error': results['relative_error'],
            'cv_score_mean': float(cv_scores.mean()),
            'cv_score_std': float(cv_scores.std())
        }
        
        logger.info(f"Model trained successfully. R²: {metrics['r2_score']:.3f}")
        
        return ai, metrics
    
    def log_to_mlflow(self, model: SmartPriceAI, metrics: Dict[str, float], 
                     X: pd.DataFrame, y: pd.Series):
        """Log model and metrics to MLflow"""
        with mlflow.start_run():
            # Log parameters
            mlflow.log_param("n_estimators", model.model.n_estimators)
            mlflow.log_param("learning_rate", model.model.learning_rate)
            mlflow.log_param("max_depth", model.model.max_depth)
            mlflow.log_param("dataset_size", len(X))
            mlflow.log_param("n_features", X.shape[1])
            
            # Log metrics
            for metric_name, metric_value in metrics.items():
                mlflow.log_metric(metric_name, metric_value)
            
            # Log model
            mlflow.sklearn.log_model(model.model, "model")
            
            # Log feature importance
            feature_importance = model.get_feature_importance()
            importance_dict = dict(feature_importance)
            mlflow.log_dict(importance_dict, "feature_importance.json")
            
            logger.info("Model logged to MLflow successfully")
    
    def save_model(self, model: SmartPriceAI, metrics: Dict[str, float]) -> str:
        """Save model to registry"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        model_filename = f"smartprice_model_{timestamp}.pkl"
        model_path = os.path.join(self.config["model_path"], model_filename)
        
        # Ensure directory exists
        os.makedirs(self.config["model_path"], exist_ok=True)
        
        # Save model
        model.save_model(model_path)
        
        # Save metadata
        metadata = {
            'timestamp': timestamp,
            'metrics': metrics,
            'model_path': model_path,
            'config': self.config
        }
        
        metadata_path = model_path.replace('.pkl', '_metadata.json')
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        logger.info(f"Model saved: {model_path}")
        
        # Update model registry
        self.model_registry[timestamp] = {
            'path': model_path,
            'metrics': metrics,
            'timestamp': timestamp
        }
        
        return model_path
    
    def evaluate_model_performance(self, metrics: Dict[str, float]) -> bool:
        """Evaluate if model meets performance criteria"""
        r2_threshold = self.config["performance_threshold"]
        current_r2 = metrics['r2_score']
        
        if current_r2 >= r2_threshold:
            logger.info(f"Model performance acceptable: R² = {current_r2:.3f} >= {r2_threshold}")
            return True
        else:
            logger.warning(f"Model performance below threshold: R² = {current_r2:.3f} < {r2_threshold}")
            return False
    
    def deploy_model(self, model_path: str) -> bool:
        """Deploy model to production"""
        try:
            # Copy model to production directory
            prod_path = os.path.join(self.config["model_path"], "production_model.pkl")
            
            # Backup current production model
            if os.path.exists(prod_path):
                backup_path = f"{prod_path}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                os.rename(prod_path, backup_path)
                logger.info(f"Backed up previous model to: {backup_path}")
            
            # Deploy new model
            import shutil
            shutil.copy2(model_path, prod_path)
            
            logger.info(f"Model deployed to production: {prod_path}")
            
            # Send notification if webhook configured
            if self.config.get("notification_webhook"):
                self.send_deployment_notification(model_path)
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to deploy model: {str(e)}")
            return False
    
    def send_deployment_notification(self, model_path: str):
        """Send deployment notification via webhook"""
        try:
            webhook_url = self.config["notification_webhook"]
            payload = {
                "text": f"🚀 SmartPrice AI Model Deployed",
                "attachments": [{
                    "color": "good",
                    "fields": [
                        {"title": "Model Path", "value": model_path, "short": False},
                        {"title": "Deployment Time", "value": datetime.now().isoformat(), "short": True}
                    ]
                }]
            }
            
            response = requests.post(webhook_url, json=payload, timeout=10)
            response.raise_for_status()
            logger.info("Deployment notification sent successfully")
            
        except Exception as e:
            logger.error(f"Failed to send notification: {str(e)}")
    
    def monitor_model_performance(self) -> Dict[str, Any]:
        """Monitor current model performance"""
        prod_model_path = os.path.join(self.config["model_path"], "production_model.pkl")
        
        if not os.path.exists(prod_model_path):
            logger.warning("No production model found for monitoring")
            return {}
        
        try:
            # Load production model
            ai = SmartPriceAI()
            ai.load_model(prod_model_path)
            
            # Load recent data for monitoring
            X, y, _ = self.load_and_preprocess_data()
            
            # Sample recent data for monitoring
            X_sample, _, y_sample, _ = train_test_split(
                X, y, test_size=0.1, random_state=42
            )
            
            # Evaluate performance
            predictions = ai.predict(X_sample)
            current_r2 = r2_score(y_sample, predictions)
            current_mae = mean_absolute_error(y_sample, predictions)
            
            performance_data = {
                'timestamp': datetime.now().isoformat(),
                'r2_score': current_r2,
                'mae': current_mae,
                'sample_size': len(X_sample)
            }
            
            # Store performance history
            self.performance_history.append(performance_data)
            
            # Keep only last 100 records
            if len(self.performance_history) > 100:
                self.performance_history = self.performance_history[-100:]
            
            logger.info(f"Model monitoring: R² = {current_r2:.3f}, MAE = {current_mae:,.0f}")
            
            return performance_data
            
        except Exception as e:
            logger.error(f"Failed to monitor model performance: {str(e)}")
            return {}
    
    def detect_data_drift(self) -> Dict[str, Any]:
        """Detect data drift in incoming data"""
        try:
            # Load current data
            X, y, _ = self.load_and_preprocess_data()
            
            # Load reference data (previous training data)
            reference_path = os.path.join(self.config["model_path"], "reference_data.pkl")
            
            if not os.path.exists(reference_path):
                logger.info("No reference data found, saving current data as reference")
                joblib.dump(X, reference_path)
                return {"drift_detected": False, "message": "Reference data created"}
            
            X_reference = joblib.dump(reference_path)
            
            # Simple drift detection based on feature means
            drift_scores = {}
            for feature in X.columns:
                current_mean = X[feature].mean()
                reference_mean = X_reference[feature].mean()
                drift_score = abs(current_mean - reference_mean) / reference_mean
                drift_scores[feature] = drift_score
            
            # Calculate overall drift score
            overall_drift = np.mean(list(drift_scores.values()))
            drift_threshold = 0.1  # 10% change threshold
            
            drift_detected = overall_drift > drift_threshold
            
            drift_info = {
                "drift_detected": drift_detected,
                "overall_drift_score": overall_drift,
                "drift_threshold": drift_threshold,
                "feature_drift_scores": drift_scores
            }
            
            if drift_detected:
                logger.warning(f"Data drift detected: {overall_drift:.3f} > {drift_threshold}")
            else:
                logger.info(f"No significant data drift: {overall_drift:.3f} <= {drift_threshold}")
            
            return drift_info
            
        except Exception as e:
            logger.error(f"Failed to detect data drift: {str(e)}")
            return {"drift_detected": False, "error": str(e)}
    
    def run_full_pipeline(self) -> bool:
        """Run the complete MLOps pipeline"""
        logger.info("Starting MLOps pipeline...")
        
        try:
            # 1. Check data freshness
            if self.check_data_freshness():
                logger.info("Data refresh recommended")
            
            # 2. Load and preprocess data
            X, y, df_processed = self.load_and_preprocess_data()
            
            # 3. Train model
            model, metrics = self.train_model(X, y)
            
            # 4. Log to MLflow
            self.log_to_mlflow(model, metrics, X, y)
            
            # 5. Evaluate performance
            performance_acceptable = self.evaluate_model_performance(metrics)
            
            # 6. Save model
            model_path = self.save_model(model, metrics)
            
            # 7. Deploy if performance is acceptable and auto-deploy is enabled
            if performance_acceptable and self.config.get("auto_deploy", True):
                deployment_success = self.deploy_model(model_path)
                if deployment_success:
                    logger.info("Model deployed successfully")
                else:
                    logger.error("Model deployment failed")
            else:
                logger.info("Model not deployed (performance or auto-deploy settings)")
            
            # 8. Monitor performance
            if self.config.get("monitoring_enabled", True):
                self.monitor_model_performance()
            
            # 9. Detect data drift
            drift_info = self.detect_data_drift()
            
            logger.info("MLOps pipeline completed successfully")
            return True
            
        except Exception as e:
            logger.error(f"MLOps pipeline failed: {str(e)}")
            return False
    
    def schedule_retraining(self):
        """Schedule automatic retraining"""
        frequency = self.config.get("retrain_frequency", "weekly")
        
        if frequency == "daily":
            schedule.every().day.at("02:00").do(self.run_full_pipeline)
        elif frequency == "weekly":
            schedule.every().monday.at("02:00").do(self.run_full_pipeline)
        elif frequency == "monthly":
            schedule.every().month.do(self.run_full_pipeline)
        
        logger.info(f"Scheduled retraining: {frequency}")
        
        # Run scheduler
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute

def main():
    """Main function for MLOps pipeline"""
    import argparse
    
    parser = argparse.ArgumentParser(description="SmartPrice AI MLOps Pipeline")
    parser.add_argument("--config", default="mlops_config.json", help="Config file path")
    parser.add_argument("--mode", choices=["run", "schedule", "monitor"], 
                      default="run", help="Pipeline mode")
    
    args = parser.parse_args()
    
    # Initialize pipeline
    pipeline = MLOpsPipeline(args.config)
    
    if args.mode == "run":
        # Run pipeline once
        success = pipeline.run_full_pipeline()
        sys.exit(0 if success else 1)
        
    elif args.mode == "schedule":
        # Schedule automatic retraining
        pipeline.schedule_retraining()
        
    elif args.mode == "monitor":
        # Run monitoring only
        performance = pipeline.monitor_model_performance()
        drift = pipeline.detect_data_drift()
        
        print("Performance Monitoring:")
        print(json.dumps(performance, indent=2))
        print("\nData Drift Detection:")
        print(json.dumps(drift, indent=2))

if __name__ == "__main__":
    main()
