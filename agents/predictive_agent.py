"""Predictive-Agent - Load Forecasting"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from agents.base_agent import BaseAgent

class PredictiveAgent(BaseAgent):
    def __init__(self, model_path='models/predictive_model.h5'):
        super().__init__('Predictive-Agent', model_path)
        self.subscribe(['agents.feedback'])
        self.history = []
        self.max_history = 12  # 12 time steps (1 hour)
        
    def collect_data(self):
        """Collect historical data for forecasting"""
        # Simulate current UE count
        current_ues = np.random.randint(2, 10)
        current_hour = datetime.now().hour
        
        self.history.append({
            'active_ues': current_ues,
            'hour': current_hour
        })
        
        # Keep only last 12 samples
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
        
        return self.history
    
    def make_decision(self, history):
        """Forecast future load"""
        if len(history) < self.max_history:
            return None  # Need enough history
        
        # Simple forecasting logic (without model)
        recent_ues = [h['active_ues'] for h in history[-3:]]
        avg_recent = np.mean(recent_ues)
        trend = recent_ues[-1] - recent_ues[0]
        
        # Predict next 15 minutes (3 steps)
        forecast = avg_recent + trend
        
        current_hour = datetime.now().hour
        is_peak_approaching = current_hour in [11, 17]  # Before 12pm, 6pm
        
        # Preemptive scaling decision
        if forecast > 15 and is_peak_approaching:
            return {
                'target_agent': 'Coordinator-Agent',
                'message_type': 'proposal',
                'priority': 'medium',
                'payload': {
                    'action': 'preemptive_scale_upf',
                    'reason': 'load_forecast_high',
                    'confidence': 0.75,
                    'details': {
                        'current_ues': recent_ues[-1],
                        'forecast_ues': forecast,
                        'forecast_horizon': '15min',
                        'recommendation': 'Scale before peak'
                    }
                }
            }
        
        return None

if __name__ == "__main__":
    agent = PredictiveAgent()
    agent.run(interval=10)



