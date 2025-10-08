"""Run All AI Agents - Production System"""
import sys
import subprocess
import time
import os
from multiprocessing import Process

def start_agent(agent_script, agent_name):
    """Start an agent in subprocess"""
    print(f"Starting {agent_name}...")
    subprocess.run([sys.executable, agent_script])

def run_all_agents():
    """Run all agents in parallel"""
    agents = [
        ('agents/adr_agent.py', 'ADR-Agent'),
        ('agents/coordinator_agent.py', 'Coordinator-Agent'),
        ('agents/executor_agent.py', 'Executor-Agent'),
    ]
    
    processes = []
    
    print("="*60)
    print("🚀 STARTING 5G AI AGENTS NETWORK")
    print("="*60)
    print()
    
    try:
        for script, name in agents:
            if os.path.exists(script):
                p = Process(target=start_agent, args=(script, name))
                p.start()
                processes.append(p)
                time.sleep(1)
            else:
                print(f"⚠️  {script} not found")
        
        print()
        print("="*60)
        print("✅ All agents running!")
        print("Press Ctrl+C to stop all agents")
        print("="*60)
        print()
        
        # Keep main process alive
        for p in processes:
            p.join()
            
    except KeyboardInterrupt:
        print("\n\nStopping all agents...")
        for p in processes:
            p.terminate()
            p.join()
        print("✅ All agents stopped")

if __name__ == "__main__":
    run_all_agents()



