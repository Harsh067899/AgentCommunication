"""Start All 7 AI Agents - Complete System"""
import subprocess
import time
import sys
import os
from multiprocessing import Process

def check_redis():
    """Check if Redis is running"""
    try:
        import redis
        r = redis.Redis(host='localhost', port=6379)
        r.ping()
        return True
    except:
        return False

def start_agent(script_path, agent_name):
    """Start an agent"""
    print(f"[START] {agent_name}")
    subprocess.run([sys.executable, script_path])

def main():
    print("="*70)
    print("🚀 STARTING 5G AI AGENTS NETWORK - COMPLETE SYSTEM")
    print("="*70)
    print()
    
    # Check Redis
    if check_redis():
        print("✅ Redis is running")
    else:
        print("⚠️  Redis not running - agents will work in standalone mode")
        print("   To install Redis:")
        print("   • Docker: docker run -d -p 6379:6379 redis")
        print("   • Windows: Download from https://redis.io/download")
        print("   • Linux: sudo apt install redis-server")
        print()
        response = input("Continue without Redis? (y/n): ")
        if response.lower() != 'y':
            return
    
    print()
    print("Starting agents...")
    print("-" * 70)
    
    # All 7 agents
    agents = [
        ('agents/adr_agent.py', 'ADR-Agent (Anomaly Detection)'),
        ('agents/predictive_agent.py', 'Predictive-Agent (Load Forecasting)'),
        ('agents/experience_agent.py', 'Experience-Agent (QoE Monitor)'),
        ('agents/ino_agent.py', 'INO-Agent (Intent Orchestrator)'),
        ('agents/coordinator_agent.py', 'Coordinator-Agent (Decision Maker)'),
        ('agents/executor_agent.py', 'Executor-Agent (Action Executor)'),
        ('agents/explainability_agent.py', 'Explainability-Agent (Transparency)'),
    ]
    
    processes = []
    
    try:
        for script, name in agents:
            if os.path.exists(script):
                p = Process(target=start_agent, args=(script, name))
                p.start()
                processes.append((p, name))
                time.sleep(0.5)
                print(f"  ✅ {name}")
            else:
                print(f"  ⚠️  {name} - file not found: {script}")
        
        print()
        print("="*70)
        print("✅ ALL 7 AGENTS ARE RUNNING!")
        print("="*70)
        print()
        print("Agent Communication Flow:")
        print("  1. ADR/Predictive/Experience → Detect issues")
        print("  2. Agents → Send proposals to Coordinator")
        print("  3. Coordinator → Approve/Reject based on priority")
        print("  4. Executor → Execute approved actions")
        print("  5. Explainability → Generate explanations")
        print()
        print("Monitor agents in separate terminal windows")
        print("Press Ctrl+C to stop all agents")
        print("="*70)
        print()
        
        # Keep running
        for p, _ in processes:
            p.join()
            
    except KeyboardInterrupt:
        print("\n\n" + "="*70)
        print("Stopping all agents...")
        print("="*70)
        for p, name in processes:
            print(f"  Stopping {name}...")
            p.terminate()
            p.join(timeout=2)
        print("\n✅ All agents stopped")

if __name__ == "__main__":
    main()



