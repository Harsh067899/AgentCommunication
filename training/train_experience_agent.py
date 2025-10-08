"""Experience-Agent Training - Random Forest for QoE Classification"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, f1_score
from sklearn.preprocessing import LabelEncoder
import joblib
from scripts.utils import Logger

def train_experience_agent(data_path='datasets/qoe_synthetic.csv', 
                           output_path='models/experience_model.pkl'):
    Logger.header("Training Experience-Agent (Random Forest)")
    
    # Load data
    df = pd.read_csv(data_path)
    Logger.success(f"Loaded {len(df)} samples")
    
    # Encode service type
    le_service = LabelEncoder()
    df['service_type_encoded'] = le_service.fit_transform(df['service_type'])
    
    # Prepare features
    feature_cols = ['latency_ms', 'jitter_ms', 'packet_loss_percent', 
                    'throughput_mbps', 'handover_count', 'signal_strength_dbm',
                    'service_type_encoded']
    
    X = df[feature_cols].values
    y = df['qoe_label'].values
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, 
                                                          stratify=y, random_state=42)
    Logger.info(f"Train: {len(X_train)}, Test: {len(X_test)}")
    
    # Train
    model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    
    Logger.section("Results")
    print(f"Train Accuracy: {accuracy_score(y_train, y_pred_train):.3f}")
    print(f"Test Accuracy: {accuracy_score(y_test, y_pred_test):.3f}")
    print(f"Test F1 Score: {f1_score(y_test, y_pred_test, average='weighted'):.3f}")
    
    Logger.section("Classification Report")
    print(classification_report(y_test, y_pred_test))
    
    # Feature importance
    Logger.section("Feature Importance")
    for feat, imp in sorted(zip(feature_cols, model.feature_importances_), 
                           key=lambda x: x[1], reverse=True):
        print(f"{feat:25s}: {imp:.3f}")
    
    # Save
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    joblib.dump({'model': model, 'label_encoder': le_service}, output_path)
    Logger.success(f"Model saved: {output_path}")
    
    return model

if __name__ == "__main__":
    train_experience_agent()



