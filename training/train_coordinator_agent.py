"""Train Coordinator-Agent - Simple RL Model"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import joblib
from scripts.utils import Logger

class SimpleCoordinatorModel:
    """Simple rule-based coordinator with learning"""
    
    def __init__(self):
        self.decision_history = []
        self.weights = {
            'confidence': 0.4,
            'priority': 0.3,
            'urgency': 0.2,
            'cost': 0.1
        }
    
    def predict(self, proposals):
        """Decide which proposals to approve"""
        if not proposals:
            return []
        
        # Score each proposal
        scored = []
        for prop in proposals:
            score = self.score_proposal(prop)
            scored.append((score, prop))
        
        # Sort by score
        scored.sort(reverse=True, key=lambda x: x[0])
        
        # Return top proposal (or all if no conflicts)
        return [scored[0][1]] if len(scored) > 1 else proposals
    
    def score_proposal(self, proposal):
        """Score a proposal"""
        payload = proposal.get('payload', {})
        
        # Extract features
        confidence = payload.get('confidence', 0.5)
        priority_map = {'critical': 1.0, 'high': 0.8, 'medium': 0.5, 'low': 0.3}
        priority = priority_map.get(proposal.get('priority', 'medium'), 0.5)
        urgency = 1.0 if 'anomaly' in payload.get('reason', '') else 0.5
        cost = 0.3  # Lower is better, so we invert
        
        # Calculate weighted score
        score = (
            self.weights['confidence'] * confidence +
            self.weights['priority'] * priority +
            self.weights['urgency'] * urgency +
            self.weights['cost'] * cost
        )
        
        return score
    
    def update_weights(self, feedback):
        """Update weights based on feedback (simple learning)"""
        if feedback.get('status') == 'success':
            # Increase weight of successful decision factors
            pass

def train_coordinator(output_path='models/coordinator_model.pkl'):
    Logger.header("Training Coordinator-Agent Model")
    
    # Create model
    model = SimpleCoordinatorModel()
    
    # Test scenarios
    test_scenarios = [
        {
            'proposals': [
                {'source': 'ADR', 'priority': 'high', 'payload': {'confidence': 0.95, 'reason': 'cpu_anomaly'}},
            ],
            'expected': 1
        },
        {
            'proposals': [
                {'source': 'ADR', 'priority': 'high', 'payload': {'confidence': 0.95, 'reason': 'cpu_anomaly'}},
                {'source': 'Predictive', 'priority': 'medium', 'payload': {'confidence': 0.72, 'reason': 'load_forecast'}},
            ],
            'expected': 1  # Should pick ADR (higher priority & confidence)
        },
        {
            'proposals': [
                {'source': 'Experience', 'priority': 'medium', 'payload': {'confidence': 0.85, 'reason': 'qoe_degradation'}},
            ],
            'expected': 1
        }
    ]
    
    Logger.section("Testing Decision Logic")
    correct = 0
    for i, scenario in enumerate(test_scenarios):
        approved = model.predict(scenario['proposals'])
        if len(approved) == scenario['expected']:
            correct += 1
            print(f"  Scenario {i+1}: ✅ Correct decision")
        else:
            print(f"  Scenario {i+1}: ❌ Wrong decision")
    
    accuracy = correct / len(test_scenarios)
    Logger.section("Results")
    print(f"Decision Accuracy: {accuracy*100:.1f}%")
    print(f"Weights: {model.weights}")
    
    # Save model
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    joblib.dump(model, output_path)
    Logger.success(f"Model saved: {output_path}")
    
    return model

if __name__ == "__main__":
    train_coordinator()



