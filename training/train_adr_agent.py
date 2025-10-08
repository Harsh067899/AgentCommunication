"""ADR-Agent Training - Isolation Forest for Anomaly Detection"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import joblib
from scripts.utils import Logger

def train_adr_agent(data_path='datasets/adr_training_data.csv', output_path='models/adr_model.pkl'):
    Logger.header("Training ADR-Agent (Isolation Forest)")
    
    # Load data
    df = pd.read_csv(data_path)
    Logger.success(f"Loaded {len(df)} samples")
    
    # Prepare features
    feature_cols = ['cpu_usage', 'memory_usage', 'active_ues', 'active_sessions',
                    'registration_rate', 'session_success_rate', 'error_count',
                    'network_latency_ms', 'packet_loss_percent']
    
    X = df[feature_cols].values
    y = (df['label'] != 'normal').astype(int)  # 0=normal, 1=anomaly
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    Logger.info(f"Train: {len(X_train)}, Test: {len(X_test)}")
    
    # Train model
    contamination = y_train.sum() / len(y_train)
    model = IsolationForest(contamination=contamination, random_state=42, n_estimators=100)
    model.fit(X_train)
    
    # Predict (Isolation Forest returns -1 for anomalies, 1 for normal)
    y_pred_train = model.predict(X_train)
    y_pred_train = (y_pred_train == -1).astype(int)
    
    y_pred_test = model.predict(X_test)
    y_pred_test = (y_pred_test == -1).astype(int)
    
    # Evaluate
    Logger.section("Training Results")
    print(f"Train Accuracy: {accuracy_score(y_train, y_pred_train):.3f}")
    print(f"Test Accuracy: {accuracy_score(y_test, y_pred_test):.3f}")
    
    Logger.section("Test Set Metrics")
    print(classification_report(y_test, y_pred_test, target_names=['Normal', 'Anomaly']))
    
    # Save model
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    joblib.dump(model, output_path)
    Logger.success(f"Model saved: {output_path}")
    
    return model

if __name__ == "__main__":
    train_adr_agent()



