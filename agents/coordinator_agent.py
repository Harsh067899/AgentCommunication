"""Coordinator-Agent - Multi-Agent Decision Coordination"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.base_agent import BaseAgent
import time

class CoordinatorAgent(BaseAgent):
    def __init__(self, model_path=None):
        super().__init__('Coordinator-Agent', model_path)
        self.subscribe(['agents.proposals'])
        self.pending_proposals = []
        self.decision_history = []
        
    def collect_data(self):
        """Collect proposals from other agents"""
        proposal = self.listen(timeout=0.1)
        if proposal and proposal.get('message_type') == 'proposal':
            self.pending_proposals.append(proposal)
        return self.pending_proposals
    
    def make_decision(self, proposals):
        """Decide on proposals"""
        if not proposals:
            return None
        
        # Check for conflicts
        if len(proposals) > 1:
            decision = self.resolve_conflicts(proposals)
        else:
            decision = self.evaluate_single_proposal(proposals[0])
        
        # Clear pending
        self.pending_proposals = []
        return decision
    
    def evaluate_single_proposal(self, proposal):
        """Evaluate single proposal"""
        payload = proposal.get('payload', {})
        confidence = payload.get('confidence', 0)
        priority = proposal.get('priority', 'medium')
        
        # Simple decision logic
        if confidence > 0.8 and priority in ['high', 'critical']:
            # Approve
            approval = {
                'target_agent': 'Executor-Agent',
                'message_type': 'approval',
                'payload': {
                    'action': payload.get('action'),
                    'approved': True,
                    'source_proposal': proposal
                }
            }
            self.publish('agents.approvals', approval)
            print(f"[Coordinator] APPROVED: {payload.get('action')}")
            return approval
        
        return None
    
    def resolve_conflicts(self, proposals):
        """Resolve conflicting proposals"""
        print(f"[Coordinator] Conflict detected: {len(proposals)} proposals")
        
        # Sort by priority and confidence
        scored_proposals = []
        for p in proposals:
            payload = p.get('payload', {})
            priority_score = {'critical': 4, 'high': 3, 'medium': 2, 'low': 1}.get(
                p.get('priority', 'medium'), 2)
            confidence = payload.get('confidence', 0)
            total_score = priority_score * confidence
            scored_proposals.append((total_score, p))
        
        # Pick highest score
        scored_proposals.sort(reverse=True, key=lambda x: x[0])
        winner = scored_proposals[0][1]
        
        print(f"[Coordinator] Selected: {winner.get('source_agent')}")
        return self.evaluate_single_proposal(winner)

if __name__ == "__main__":
    agent = CoordinatorAgent()
    agent.run(interval=2)



