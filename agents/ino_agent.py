"""INO-Agent - Intent-based Network Orchestrator"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.base_agent import BaseAgent

class INOAgent(BaseAgent):
    def __init__(self):
        super().__init__('INO-Agent')
        self.subscribe(['operator.intents'])
        
        # Intent-to-policy mapping
        self.intent_templates = {
            'scale_upf': {
                'action': 'scale_upf',
                'target': 'upf',
                'type': 'horizontal'
            },
            'prioritize_video': {
                'action': 'set_qos',
                'service': 'video_streaming',
                'priority': 'high'
            },
            'block_traffic': {
                'action': 'block_traffic',
                'type': 'firewall_rule'
            }
        }
    
    def collect_data(self):
        """Listen for operator intents"""
        return None  # Intent-driven, not data-driven
    
    def make_decision(self, data):
        """Translate intent to policy"""
        return None  # Waits for operator messages
    
    def handle_message(self, message):
        """Handle operator intent"""
        if message.get('message_type') == 'intent':
            intent_text = message.get('payload', {}).get('intent', '')
            policy = self.parse_intent(intent_text)
            
            if policy:
                # Send as proposal
                proposal = {
                    'target_agent': 'Coordinator-Agent',
                    'message_type': 'proposal',
                    'priority': 'medium',
                    'payload': {
                        'action': policy['action'],
                        'reason': 'operator_intent',
                        'confidence': 0.90,
                        'details': policy
                    }
                }
                self.publish('agents.proposals', proposal)
    
    def parse_intent(self, intent_text):
        """Parse natural language intent to policy"""
        intent_lower = intent_text.lower()
        
        if 'scale' in intent_lower and 'upf' in intent_lower:
            return self.intent_templates['scale_upf']
        elif 'prioritize' in intent_lower and 'video' in intent_lower:
            return self.intent_templates['prioritize_video']
        elif 'block' in intent_lower:
            return self.intent_templates['block_traffic']
        
        return None

if __name__ == "__main__":
    agent = INOAgent()
    agent.run(interval=5)



