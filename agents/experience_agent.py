"""Experience-Agent - Quality of Experience Monitor"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import joblib
from agents.base_agent import BaseAgent
from scripts.utils import ping_latency, measure_packet_loss

class ExperienceAgent(BaseAgent):
    def __init__(self, model_path='models/experience_model.pkl'):
        super().__init__('Experience-Agent', model_path)
        self.subscribe(['agents.feedback'])
        
        # Load model and encoder
        if self.model:
            model_data = self.model
            self.model = model_data['model']
            self.label_encoder = model_data['label_encoder']
        
    def collect_data(self):
        """Collect QoE metrics"""
        # Measure current network quality
        latency = ping_latency()
        packet_loss = measure_packet_loss()
        
        # Simulate other metrics
        jitter = np.random.uniform(2, 15)
        throughput = np.random.uniform(10, 40)
        handover_count = 0
        signal_strength = np.random.uniform(-100, -80)
        service_type = 0  # video_streaming encoded
        
        features = np.array([[
            latency,
            jitter,
            packet_loss,
            throughput,
            handover_count,
            signal_strength,
            service_type
        ]])
        
        return features
    
    def make_decision(self, features):
        """Classify QoE and suggest actions"""
        if self.model is None:
            return None
        
        # Predict QoE
        qoe_label = self.model.predict(features)[0]
        
        # If QoE is poor or fair, suggest improvement
        if qoe_label in ['poor', 'fair']:
            return {
                'target_agent': 'Coordinator-Agent',
                'message_type': 'proposal',
                'priority': 'medium' if qoe_label == 'fair' else 'high',
                'payload': {
                    'action': 'improve_qos',
                    'reason': f'qoe_{qoe_label}_detected',
                    'confidence': 0.85,
                    'details': {
                        'current_qoe': qoe_label,
                        'latency': features[0][0],
                        'packet_loss': features[0][2],
                        'recommendation': 'Prioritize traffic or scale resources'
                    }
                }
            }
        
        return None

if __name__ == "__main__":
    agent = ExperienceAgent()
    agent.run(interval=10)



