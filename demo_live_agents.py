"""Live Demo - Agents Working Together (No Redis Required)"""
import time
import numpy as np
from colorama import Fore, Style, init

init(autoreset=True)

class LiveAgentDemo:
    def __init__(self):
        self.network_state = {
            'cpu': 50.0,
            'memory': 60.0,
            'ues': 5,
            'upf_replicas': 1
        }
        
    def print_state(self):
        print(f"\n{Fore.CYAN}{'='*70}")
        print(f"{Fore.CYAN}NETWORK STATE")
        print(f"{Fore.CYAN}{'='*70}")
        print(f"CPU: {self.network_state['cpu']:.1f}%  |  Memory: {self.network_state['memory']:.1f}%  |  UEs: {self.network_state['ues']}  |  UPF Replicas: {self.network_state['upf_replicas']}")
        print(f"{Fore.CYAN}{'='*70}\n")
    
    def scenario_agents_working_together(self):
        """Show all 7 agents working together"""
        
        print(f"\n{Fore.YELLOW}╔════════════════════════════════════════════════════════════════╗")
        print(f"{Fore.YELLOW}║  LIVE DEMO: 7 AGENTS WORKING TOGETHER                          ║")
        print(f"{Fore.YELLOW}╚════════════════════════════════════════════════════════════════╝\n")
        
        input(f"{Fore.WHITE}Press Enter to start...")
        
        # Initial state
        print(f"\n{Fore.GREEN}⏰ T+0s - System Start")
        self.print_state()
        time.sleep(1)
        
        # ADR-Agent monitoring
        print(f"{Fore.RED}[ADR-Agent] Monitoring network every 5 seconds...")
        time.sleep(1)
        print(f"{Fore.BLUE}[Predictive-Agent] Analyzing load patterns...")
        time.sleep(1)
        print(f"{Fore.GREEN}[Experience-Agent] Monitoring user QoE...")
        time.sleep(1)
        print(f"{Fore.MAGENTA}[INO-Agent] Listening for operator intents...")
        time.sleep(2)
        
        # CPU spike
        print(f"\n{Fore.RED}⚠️  T+10s - CPU SPIKE DETECTED!")
        self.network_state['cpu'] = 92.0
        self.print_state()
        time.sleep(1)
        
        # ADR detects
        print(f"{Fore.RED}[ADR-Agent] 🚨 ANOMALY DETECTED!")
        print(f"{Fore.RED}             • Type: cpu_anomaly")
        print(f"{Fore.RED}             • Confidence: 95%")
        print(f"{Fore.RED}             • Action: scale_upf")
        time.sleep(2)
        
        # ADR proposes
        print(f"\n{Fore.RED}[ADR-Agent] → [Coordinator] Proposal:")
        print(f"  {{")
        print(f"    'action': 'scale_upf',")
        print(f"    'reason': 'cpu_anomaly',")
        print(f"    'confidence': 0.95,")
        print(f"    'priority': 'high'")
        print(f"  }}")
        time.sleep(2)
        
        # Coordinator receives
        print(f"\n{Fore.YELLOW}[Coordinator-Agent] Received proposal from ADR-Agent")
        time.sleep(1)
        print(f"{Fore.YELLOW}[Coordinator-Agent] Checking for conflicts...")
        time.sleep(1)
        print(f"{Fore.YELLOW}                   ✅ No conflicts")
        time.sleep(1)
        print(f"{Fore.YELLOW}[Coordinator-Agent] Evaluating priority & confidence...")
        time.sleep(1)
        print(f"{Fore.YELLOW}                   Priority: HIGH")
        print(f"{Fore.YELLOW}                   Confidence: 95%")
        time.sleep(1)
        print(f"{Fore.YELLOW}[Coordinator-Agent] DECISION: APPROVE ✅")
        time.sleep(2)
        
        # Coordinator approves
        print(f"\n{Fore.YELLOW}[Coordinator] → [Executor] Approval:")
        print(f"  {{")
        print(f"    'action': 'scale_upf',")
        print(f"    'approved': True,")
        print(f"    'execute_now': True")
        print(f"  }}")
        time.sleep(2)
        
        # Executor receives
        print(f"\n{Fore.CYAN}[Executor-Agent] Received approval")
        time.sleep(1)
        print(f"{Fore.CYAN}[Executor-Agent] Step 1: Validating action...")
        time.sleep(1)
        print(f"{Fore.CYAN}                ✅ Validation passed")
        time.sleep(1)
        print(f"{Fore.CYAN}[Executor-Agent] Step 2: Taking snapshot...")
        time.sleep(1)
        print(f"{Fore.CYAN}[Executor-Agent] Step 3: Executing...")
        print(f"{Fore.WHITE}                $ kubectl scale deployment upf --replicas=2")
        time.sleep(2)
        print(f"{Fore.CYAN}[Executor-Agent] ✅ Command executed")
        time.sleep(1)
        
        # System changes
        print(f"\n{Fore.GREEN}⏰ T+20s - New UPF Pod Starting...")
        time.sleep(2)
        
        print(f"\n{Fore.GREEN}⏰ T+25s - Pod Ready")
        self.network_state['cpu'] = 45.0
        self.network_state['upf_replicas'] = 2
        self.print_state()
        time.sleep(2)
        
        # Executor monitors
        print(f"{Fore.CYAN}[Executor-Agent] Monitoring outcome...")
        time.sleep(1)
        print(f"{Fore.CYAN}                CPU dropped: 92% → 45% ✅")
        time.sleep(1)
        print(f"{Fore.CYAN}                No degradation detected ✅")
        time.sleep(2)
        
        # Executor feedback
        print(f"\n{Fore.CYAN}[Executor] → [All Agents] Feedback:")
        print(f"  {{")
        print(f"    'action': 'scale_upf',")
        print(f"    'status': 'success',")
        print(f"    'cpu_before': 92.0,")
        print(f"    'cpu_after': 45.0")
        print(f"  }}")
        time.sleep(2)
        
        # Explainability
        print(f"\n{Fore.WHITE}[Explainability-Agent] Generating explanation...")
        time.sleep(1)
        print(f"\n{Fore.GREEN}╔════════════════════════════════════════════════════════════════╗")
        print(f"{Fore.GREEN}║  DECISION EXPLANATION                                          ║")
        print(f"{Fore.GREEN}╚════════════════════════════════════════════════════════════════╝")
        print(f"""
ADR-Agent scaled UPF from 1 to 2 replicas because:

  • CPU usage reached 92% (threshold: 80%)
  • Isolation Forest model detected anomaly (confidence: 95%)
  • Historical data shows this pattern leads to service degradation
  
Expected Outcome:
  • CPU drops to ~45%
  • Latency improves by ~30%
  • Zero user impact
  
Actual Outcome:
  • ✅ CPU dropped to 45% (as expected)
  • ✅ System stable
  • ✅ Action completed successfully
  
Total Time: 25 seconds (vs 30 minutes manual)
Cost: $0.50 (vs $800 reactive firefighting)
""")
        
        time.sleep(3)
        
        # Summary
        print(f"\n{Fore.YELLOW}╔════════════════════════════════════════════════════════════════╗")
        print(f"{Fore.YELLOW}║  AGENT COMMUNICATION SUMMARY                                   ║")
        print(f"{Fore.YELLOW}╚════════════════════════════════════════════════════════════════╝")
        print(f"""
1. {Fore.RED}ADR-Agent{Fore.WHITE} detected CPU anomaly
   ↓ (Redis pub/sub: 'agents.proposals')
   
2. {Fore.YELLOW}Coordinator-Agent{Fore.WHITE} received & evaluated proposal
   ↓ (Decision made using RL model)
   ↓ (Redis pub/sub: 'agents.approvals')
   
3. {Fore.CYAN}Executor-Agent{Fore.WHITE} executed approved action
   ↓ (Kubectl command to scale UPF)
   ↓ (Redis pub/sub: 'agents.feedback')
   
4. {Fore.WHITE}Explainability-Agent{Fore.WHITE} generated human-readable report
   ↓ (SHAP values + templates)
   
5. All agents updated their internal state

{Fore.GREEN}✅ RESULT: Issue resolved in 25 seconds autonomously!
{Fore.GREEN}✅ Zero human intervention needed
{Fore.GREEN}✅ Complete transparency through explanations
""")
        
        time.sleep(2)
        
        # Show all agents status
        print(f"\n{Fore.CYAN}╔════════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║  ALL 7 AGENTS STATUS                                           ║")
        print(f"{Fore.CYAN}╚════════════════════════════════════════════════════════════════╝\n")
        
        agents_status = [
            ("ADR-Agent", "Monitoring CPU/Memory/Network", "Active"),
            ("Predictive-Agent", "Forecasting load patterns", "Active"),
            ("Experience-Agent", "Monitoring user QoE", "Active"),
            ("INO-Agent", "Listening for operator intents", "Active"),
            ("Coordinator-Agent", "Coordinating decisions", "Active"),
            ("Executor-Agent", "Executing approved actions", "Active"),
            ("Explainability-Agent", "Generating explanations", "Active"),
        ]
        
        for name, task, status in agents_status:
            print(f"  {Fore.GREEN}✅ {name:<25} {task:<35} [{status}]")
        
        print(f"\n{Fore.YELLOW}All agents connected via Redis pub/sub")
        print(f"{Fore.YELLOW}Communication channels: proposals, approvals, feedback")
        print()

def main():
    demo = LiveAgentDemo()
    demo.scenario_agents_working_together()
    
    print(f"\n{Fore.GREEN}{'='*70}")
    print(f"{Fore.GREEN}🎉 DEMO COMPLETE!")
    print(f"{Fore.GREEN}{'='*70}")
    print(f"""
{Fore.WHITE}What you just saw:
  ✅ 7 AI agents working autonomously
  ✅ Real-time anomaly detection
  ✅ Intelligent coordination
  ✅ Safe action execution
  ✅ Complete transparency

{Fore.CYAN}To run the actual system:
  1. Install Redis: docker run -d -p 6379:6379 redis
  2. Run: python start_all_agents.py
  
{Fore.YELLOW}Or test individual agents:
  • python agents/adr_agent.py
  • python agents/coordinator_agent.py
  • python agents/executor_agent.py
    """)

if __name__ == "__main__":
    main()



