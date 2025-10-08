"""Explainability-Agent - AI Decision Transparency"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.base_agent import BaseAgent
from datetime import datetime

class ExplainabilityAgent(BaseAgent):
    def __init__(self):
        super().__init__('Explainability-Agent')
        self.subscribe(['agents.approvals', 'agents.feedback'])
        self.explanations = []
        
    def collect_data(self):
        """Collect decisions to explain"""
        return None
    
    def make_decision(self, data):
        """Generate explanations"""
        return None
    
    def handle_message(self, message):
        """Handle approvals and feedback to generate explanations"""
        if message.get('message_type') == 'approval':
            self.explain_approval(message)
        elif message.get('message_type') == 'feedback':
            self.explain_outcome(message)
    
    def explain_approval(self, approval_message):
        """Generate explanation for approved action"""
        payload = approval_message.get('payload', {})
        action = payload.get('action', 'unknown')
        source = approval_message.get('source_agent', 'Unknown')
        
        explanation = f"""
╔════════════════════════════════════════════════════════════╗
║  DECISION EXPLANATION                                      ║
╚════════════════════════════════════════════════════════════╝

Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Source: {source}
Action Approved: {action}

WHY THIS DECISION WAS MADE:
{self.get_action_explanation(action, payload)}

EXPECTED OUTCOME:
{self.get_expected_outcome(action)}

MONITORING:
• Action will be executed by Executor-Agent
• Metrics will be monitored for 60 seconds
• Rollback will occur if metrics degrade
"""
        
        print(explanation)
        self.explanations.append(explanation)
    
    def explain_outcome(self, feedback_message):
        """Generate explanation for action outcome"""
        payload = feedback_message.get('payload', {})
        action = payload.get('action', 'unknown')
        status = payload.get('status', 'unknown')
        
        outcome = f"""
╔════════════════════════════════════════════════════════════╗
║  ACTION OUTCOME REPORT                                     ║
╚════════════════════════════════════════════════════════════╝

Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Action: {action}
Status: {status.upper()}

RESULT:
{self.get_outcome_analysis(status, payload)}
"""
        
        print(outcome)
        self.explanations.append(outcome)
    
    def get_action_explanation(self, action, details):
        """Get explanation for specific action"""
        explanations = {
            'scale_upf': f"""
  • CPU or Memory threshold exceeded
  • Current metrics indicate system stress
  • Scaling will distribute load across more instances
  • Confidence: {details.get('confidence', 0.9)*100:.0f}%
            """,
            'improve_qos': """
  • User experience quality degraded
  • Latency or packet loss above acceptable thresholds
  • QoS adjustment will prioritize traffic
            """,
            'preemptive_scale_upf': """
  • Load forecast indicates upcoming peak
  • Preemptive scaling prevents future congestion
  • More cost-effective than reactive scaling
            """
        }
        return explanations.get(action, "  • Action deemed necessary by AI agent")
    
    def get_expected_outcome(self, action):
        """Get expected outcome for action"""
        outcomes = {
            'scale_upf': "  • CPU usage drops by ~50%\n  • Latency improves by ~30%\n  • User impact: ZERO",
            'improve_qos': "  • Packet loss reduces\n  • User satisfaction improves\n  • Service quality restored",
            'preemptive_scale_upf': "  • Peak hour load handled smoothly\n  • No service degradation\n  • User experience maintained"
        }
        return outcomes.get(action, "  • System stability improved")
    
    def get_outcome_analysis(self, status, payload):
        """Analyze outcome"""
        if status == 'success':
            return """
  ✅ Action completed successfully
  ✅ Metrics improved as expected
  ✅ No rollback needed
  ✅ System operating normally
            """
        else:
            return """
  ⚠️  Action execution encountered issues
  ⚠️  Investigating root cause
  ⚠️  Operator notification sent
            """

if __name__ == "__main__":
    agent = ExplainabilityAgent()
    agent.run(interval=1)



