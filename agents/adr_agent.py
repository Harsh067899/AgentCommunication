"""ADR-Agent - Anomaly Detection & Remediation"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import requests
from agents.base_agent import BaseAgent
from scripts.utils import ping_latency, measure_packet_loss

class ADRAgent(BaseAgent):
    def __init__(self, model_path='models/adr_model.pkl', api_url='http://13.204.169.29:9998'):
        super().__init__('ADR-Agent', model_path)
        self.api_url = api_url
        self.subscribe(['agents.feedback', 'agents.approvals'])
        self.last_metrics = {}
        
    def collect_data(self):
        """Collect real-time metrics"""
        try:
            response = requests.get(f"{self.api_url}/metrics/real-time", timeout=5)
            metrics = response.json()
        except:
            metrics = {'cpu_usage': 5.0, 'memory_usage': 60.0, 'active_ues': 2, 
                      'active_sessions': 3, 'total_registrations': 6}
        
        features = np.array([[
            metrics.get('cpu_usage', 5.0),
            metrics.get('memory_usage', 60.0),
            metrics.get('active_ues', 2),
            metrics.get('active_sessions', 3),
            0.5,  # registration_rate
            100.0,  # session_success_rate
            0,  # error_count
            ping_latency(),
            measure_packet_loss()
        ]])
        
        self.last_metrics = metrics
        return features
    
    def make_decision(self, features):
        """Detect anomalies"""
        if self.model is None:
            return None
        
        # Predict (-1 = anomaly, 1 = normal)
        prediction = self.model.predict(features)[0]
        
        if prediction == -1:  # Anomaly detected
            anomaly_type = self.classify_anomaly(features[0])
            action = self.get_remediation_action(anomaly_type)
            
            return {
                'target_agent': 'Coordinator-Agent',
                'message_type': 'proposal',
                'priority': 'high',
                'payload': {
                    'action': action,
                    'reason': f'{anomaly_type}_detected',
                    'confidence': 0.95,
                    'details': {
                        'anomaly_type': anomaly_type,
                        'cpu': self.last_metrics.get('cpu_usage', 0),
                        'memory': self.last_metrics.get('memory_usage', 0),
                        'proposed_action': action
                    }
                }
            }
        return None
    
    def classify_anomaly(self, features):
        """Classify anomaly type"""
        cpu, memory, _, _, _, success_rate, errors, latency, loss = features
        
        if cpu > 80:
            return 'cpu_anomaly'
        elif memory > 85:
            return 'memory_anomaly'
        elif latency > 100 or loss > 2:
            return 'network_anomaly'
        elif success_rate < 80:
            return 'session_failure'
        return 'unknown_anomaly'
    
    def get_remediation_action(self, anomaly_type):
        """Get remediation action"""
        actions = {
            'cpu_anomaly': 'scale_upf',
            'memory_anomaly': 'scale_upf',
            'network_anomaly': 'check_network',
            'session_failure': 'restart_service'
        }
        return actions.get(anomaly_type, 'investigate')

if __name__ == "__main__":
    agent = ADRAgent()
    agent.run(interval=5)



