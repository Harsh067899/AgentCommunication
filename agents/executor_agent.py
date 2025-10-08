"""Executor-Agent - Safe Action Execution"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import subprocess
import time
from agents.base_agent import BaseAgent

class ExecutorAgent(BaseAgent):
    def __init__(self):
        super().__init__('Executor-Agent')
        self.subscribe(['agents.approvals'])
        self.execution_log = []
        
    def collect_data(self):
        """Not applicable for executor"""
        return None
    
    def make_decision(self, data):
        """Executor doesn't make decisions, executes approved actions"""
        return None
    
    def handle_message(self, message):
        """Handle approved actions"""
        if message.get('message_type') == 'approval':
            action = message.get('payload', {}).get('action')
            if action:
                self.execute_action(action, message.get('payload', {}))
    
    def execute_action(self, action, details):
        """Execute approved action"""
        print(f"[Executor] Executing: {action}")
        
        # Validate
        if not self.validate_action(action):
            print(f"[Executor] Validation failed: {action}")
            return False
        
        # Take snapshot
        metrics_before = self.take_snapshot()
        
        # Execute
        success = False
        if action == 'scale_upf':
            success = self.scale_upf(details)
        elif action == 'restart_service':
            success = self.restart_service(details)
        elif action == 'check_network':
            success = self.check_network()
        
        # Monitor result
        time.sleep(5)
        metrics_after = self.take_snapshot()
        
        # Publish feedback
        feedback = {
            'message_type': 'feedback',
            'payload': {
                'action': action,
                'status': 'success' if success else 'failed',
                'metrics_before': metrics_before,
                'metrics_after': metrics_after
            }
        }
        self.publish('agents.feedback', feedback)
        
        # Log
        self.execution_log.append(feedback)
        return success
    
    def validate_action(self, action):
        """Validate action before execution"""
        allowed_actions = ['scale_upf', 'restart_service', 'check_network', 
                          'set_qos', 'block_traffic']
        return action in allowed_actions
    
    def take_snapshot(self):
        """Take current metrics snapshot"""
        # Simplified snapshot
        return {'timestamp': time.time()}
    
    def scale_upf(self, details):
        """Scale UPF component"""
        try:
            current_replicas = details.get('current_replicas', 1)
            proposed_replicas = details.get('proposed_replicas', 2)
            
            # Simulated kubectl command
            cmd = f"kubectl scale deployment upf --replicas={proposed_replicas}"
            print(f"[Executor] Would run: {cmd}")
            
            # In production, uncomment:
            # subprocess.run(cmd.split(), check=True)
            
            return True
        except Exception as e:
            print(f"[Executor] Scale error: {e}")
            return False
    
    def restart_service(self, details):
        """Restart service"""
        try:
            service = details.get('service', 'amf')
            cmd = f"kubectl rollout restart deployment {service}"
            print(f"[Executor] Would run: {cmd}")
            return True
        except Exception as e:
            print(f"[Executor] Restart error: {e}")
            return False
    
    def check_network(self):
        """Check network status"""
        print(f"[Executor] Checking network...")
        return True

if __name__ == "__main__":
    agent = ExecutorAgent()
    agent.run(interval=1)



