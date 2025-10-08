"""INO-Agent with GenAI - Intent-based Network Orchestrator using LLM"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import json
import requests
from agents.base_agent import BaseAgent

class INOAgentGenAI(BaseAgent):
    """Intent-based orchestrator powered by LLM"""
    
    def __init__(self, api_key=None, use_local=True):
        super().__init__('INO-Agent-GenAI')
        self.subscribe(['operator.intents'])
        
        # API Configuration
        self.use_local = use_local
        self.api_key = api_key or os.getenv('GROQ_API_KEY')
        
        # Groq API (Free tier available)
        self.groq_url = "https://api.groq.com/openai/v1/chat/completions"
        
        # System prompt for network orchestration
        self.system_prompt = """You are a 5G network orchestration AI assistant.
Your task is to convert natural language intents into structured network policies.

Available actions:
- scale_upf: Scale UPF component (up/down)
- restart_service: Restart network service
- set_qos: Set Quality of Service parameters
- block_traffic: Block traffic from source
- allow_traffic: Allow traffic from source
- prioritize_traffic: Prioritize specific traffic type

Response format (JSON only):
{
    "action": "action_name",
    "target": "component_name",
    "details": {
        "key": "value"
    },
    "confidence": 0.9
}

Examples:
Intent: "Scale UPF to handle more traffic"
Response: {"action": "scale_upf", "target": "upf", "details": {"direction": "up", "reason": "high_load"}, "confidence": 0.95}

Intent: "Prioritize video streaming for premium users"
Response: {"action": "set_qos", "target": "upf", "details": {"service": "video_streaming", "users": "premium", "priority": "high"}, "confidence": 0.90}
"""
    
    def collect_data(self):
        """Listen for operator intents"""
        return None
    
    def make_decision(self, data):
        """Process intent using LLM"""
        return None
    
    def handle_message(self, message):
        """Handle operator intent with GenAI"""
        if message.get('message_type') == 'intent':
            intent_text = message.get('payload', {}).get('intent', '')
            print(f"\n[INO-Agent-GenAI] Received intent: {intent_text}")
            
            # Parse with LLM
            policy = self.parse_intent_with_llm(intent_text)
            
            if policy:
                print(f"[INO-Agent-GenAI] Generated policy: {json.dumps(policy, indent=2)}")
                
                # Send as proposal
                proposal = {
                    'target_agent': 'Coordinator-Agent',
                    'message_type': 'proposal',
                    'priority': 'medium',
                    'payload': {
                        'action': policy.get('action'),
                        'reason': 'operator_intent',
                        'confidence': policy.get('confidence', 0.85),
                        'details': policy.get('details', {})
                    }
                }
                self.publish('agents.proposals', proposal)
                print(f"[INO-Agent-GenAI] Proposal sent to Coordinator")
    
    def parse_intent_with_llm(self, intent_text):
        """Parse intent using LLM (Groq or local fallback)"""
        
        # Try Groq API first
        if self.api_key and not self.use_local:
            policy = self.call_groq_api(intent_text)
            if policy:
                return policy
        
        # Fallback to rule-based parsing
        return self.rule_based_parse(intent_text)
    
    def call_groq_api(self, intent_text):
        """Call Groq API for intent parsing"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": "llama3-8b-8192",  # Fast & free model
                "messages": [
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": f"Intent: {intent_text}\n\nGenerate policy JSON:"}
                ],
                "temperature": 0.3,
                "max_tokens": 200
            }
            
            response = requests.post(self.groq_url, headers=headers, json=payload, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                content = result['choices'][0]['message']['content']
                
                # Extract JSON from response
                if '{' in content and '}' in content:
                    json_start = content.index('{')
                    json_end = content.rindex('}') + 1
                    policy_json = content[json_start:json_end]
                    return json.loads(policy_json)
            
        except Exception as e:
            print(f"[INO-Agent-GenAI] API error: {e}")
        
        return None
    
    def rule_based_parse(self, intent_text):
        """Fallback rule-based parsing"""
        intent_lower = intent_text.lower()
        
        # Scale UPF
        if 'scale' in intent_lower and 'upf' in intent_lower:
            direction = 'up' if any(word in intent_lower for word in ['up', 'more', 'increase', 'handle']) else 'down'
            return {
                "action": "scale_upf",
                "target": "upf",
                "details": {
                    "direction": direction,
                    "reason": "operator_request"
                },
                "confidence": 0.85
            }
        
        # Prioritize traffic
        elif 'prioritize' in intent_lower or 'priority' in intent_lower:
            service = 'video_streaming' if 'video' in intent_lower else 'web_browsing'
            users = 'premium' if 'premium' in intent_lower else 'all'
            return {
                "action": "set_qos",
                "target": "upf",
                "details": {
                    "service": service,
                    "users": users,
                    "priority": "high"
                },
                "confidence": 0.80
            }
        
        # Block traffic
        elif 'block' in intent_lower:
            return {
                "action": "block_traffic",
                "target": "firewall",
                "details": {
                    "type": "blacklist",
                    "reason": "security"
                },
                "confidence": 0.90
            }
        
        # Restart service
        elif 'restart' in intent_lower:
            service = 'amf' if 'amf' in intent_lower else 'upf' if 'upf' in intent_lower else 'smf'
            return {
                "action": "restart_service",
                "target": service,
                "details": {
                    "reason": "operator_request"
                },
                "confidence": 0.85
            }
        
        return None

# Test function
def test_ino_genai():
    """Test INO-Agent with GenAI"""
    agent = INOAgentGenAI(use_local=True)
    
    test_intents = [
        "Scale UPF to handle more traffic",
        "Prioritize video streaming for premium users",
        "Block suspicious traffic from IP 192.168.1.50",
        "Restart AMF service",
        "Increase UPF capacity by 50%"
    ]
    
    print("="*70)
    print("🧪 TESTING INO-AGENT WITH GENAI")
    print("="*70)
    
    for intent in test_intents:
        print(f"\n📝 Intent: {intent}")
        policy = agent.parse_intent_with_llm(intent)
        if policy:
            print(f"✅ Policy: {json.dumps(policy, indent=2)}")
        else:
            print("❌ Could not parse intent")
    
    print("\n" + "="*70)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        test_ino_genai()
    else:
        agent = INOAgentGenAI()
        agent.run(interval=5)



