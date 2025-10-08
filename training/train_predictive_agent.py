"""Predictive-Agent Training - LSTM for Load Forecasting"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_absolute_percentage_error
import joblib
from scripts.utils import Logger

try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import LSTM, Dense, Dropout
    TENSORFLOW_AVAILABLE = True
except:
    TENSORFLOW_AVAILABLE = False

def create_sequences(data, lookback=12, forecast=3):
    X, y = [], []
    for i in range(len(data) - lookback - forecast + 1):
        X.append(data[i:i+lookback])
        y.append(data[i+lookback:i+lookback+forecast])
    return np.array(X), np.array(y)

def train_predictive_agent(data_path='datasets/predictive_synthetic.csv', 
                           output_path='models/predictive_model.h5',
                           epochs=50):
    Logger.header("Training Predictive-Agent (LSTM)")
    
    if not TENSORFLOW_AVAILABLE:
        Logger.error("TensorFlow not available, using Prophet fallback")
        return train_with_prophet(data_path, output_path)
    
    # Load data
    df = pd.read_csv(data_path)
    Logger.success(f"Loaded {len(df)} samples")
    
    # Prepare features
    features = ['active_ues', 'registration_rate', 'session_rate', 'hour_of_day']
    data = df[features].values
    
    # Scale
    scaler = MinMaxScaler()
    data_scaled = scaler.fit_transform(data)
    
    # Create sequences (12 steps input, 3 steps output)
    X, y = create_sequences(data_scaled, lookback=12, forecast=3)
    
    # Split
    split = int(0.8 * len(X))
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]
    
    Logger.info(f"Train: {len(X_train)}, Test: {len(X_test)}")
    
    # Build LSTM model
    model = Sequential([
        LSTM(64, activation='relu', return_sequences=True, input_shape=(12, len(features))),
        Dropout(0.2),
        LSTM(32, activation='relu'),
        Dropout(0.2),
        Dense(3 * len(features))
    ])
    
    model.compile(optimizer='adam', loss='mse', metrics=['mae'])
    
    # Train
    history = model.fit(X_train, y_train.reshape(len(y_train), -1),
                       epochs=epochs, batch_size=32, validation_split=0.2, 
                       verbose=0)
    
    # Evaluate
    y_pred = model.predict(X_test)
    y_pred = y_pred.reshape(-1, 3, len(features))
    
    # Calculate MAPE for active_ues (first feature)
    y_test_ues = scaler.inverse_transform(y_test.reshape(-1, len(features)))[:, 0].reshape(-1, 3)
    y_pred_ues = scaler.inverse_transform(y_pred.reshape(-1, len(features)))[:, 0].reshape(-1, 3)
    
    mape = mean_absolute_percentage_error(y_test_ues.flatten(), y_pred_ues.flatten())
    
    Logger.section("Results")
    print(f"Test MAPE: {mape:.3f} ({mape*100:.1f}%)")
    print(f"Final Training Loss: {history.history['loss'][-1]:.4f}")
    print(f"Final Validation Loss: {history.history['val_loss'][-1]:.4f}")
    
    # Save
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    model.save(output_path)
    joblib.dump(scaler, output_path.replace('.h5', '_scaler.pkl'))
    Logger.success(f"Model saved: {output_path}")
    
    return model

def train_with_prophet(data_path, output_path):
    Logger.info("Using Prophet (simpler, faster)")
    # Prophet implementation here if needed
    pass

if __name__ == "__main__":
    train_predictive_agent()



