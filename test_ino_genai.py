"""Test INO-Agent GenAI without Redis"""
import json

# Simple intent parser test
def parse_intent_with_rules(intent_text):
    """Rule-based intent parsing"""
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

# Test
print("="*70)
print("🧪 TESTING INO-AGENT WITH GENAI (Rule-based)")
print("="*70)

test_intents = [
    "Scale UPF to handle more traffic",
    "Prioritize video streaming for premium users",
    "Block suspicious traffic from IP 192.168.1.50",
    "Restart AMF service",
    "Increase UPF capacity by 50%",
    "Set high priority for gaming traffic",
    "Scale down UPF to save costs"
]

for intent in test_intents:
    print(f"\n📝 Intent: {intent}")
    policy = parse_intent_with_rules(intent)
    if policy:
        print(f"✅ Policy Generated:")
        print(json.dumps(policy, indent=2))
    else:
        print("❌ Could not parse intent")

print("\n" + "="*70)
print("✅ All intent parsing tests completed!")
print("="*70)

print("""
To use with real LLM (Groq API):
1. Get free API key from: https://console.groq.com
2. Set environment variable: GROQ_API_KEY=your_key
3. Run: python agents/ino_agent_genai.py

With LLM, the agent can understand more complex intents like:
- "I need to handle 50% more users during lunch hour"
- "Video quality is degrading for premium customers"
- "Prepare the network for a major event tomorrow"
""")



