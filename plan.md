# 🤖 5G Network AI Agent Training Project - Complete Prompt

## 📋 Project Context

You have a **fully functional 5G Standalone (SA) core network** with:
- **Open5GS v2.7.6** running 8 core network functions (AMF, SMF, UPF, NRF, PCF, AUSF, UDM, UDR)
- **UERANSIM v3.2.7** for RAN simulation (gNB + multiple UEs)
- **Real-time monitoring stack**: Prometheus + custom metrics exporter + FastAPI gateway
- **Public access**: All services exposed on AWS EC2 (13.204.169.29)
- **Live data**: Currently 2-3 active UEs, real 5G registrations and PDU sessions

## 🎯 Project Objective

**Build and train 7 autonomous AI agents** that can:
1. **Monitor** real-time 5G network performance
2. **Detect** anomalies and predict network issues
3. **Execute** automated remediation actions
4. **Optimize** network resources and user experience
5. **Explain** their decisions to human operators

## 🤖 The 7 AI Agents to Build

### **Phase 1: Foundation Agents (Weeks 1-4)**

#### 1️⃣ **ADR-Agent** (Anomaly Detection & Remediation)
**Problem to Solve**: Manual detection of network issues is too slow; by the time operators notice high CPU or memory, UEs are already experiencing service degradation.

**Solution**:
- Train an **Isolation Forest** model on real 5G metrics (CPU, memory, UE count, session success rate)
- Detect anomalies in real-time (e.g., CPU spike, memory leak, UE surge)
- Automatically trigger actions (scale components, restart services, alert operators)

**Training Approach**:
```python
# Collect baseline data (normal operation)
- Run 5G network for 24-48 hours
- Collect metrics every 5 seconds
- Label: "normal"

# Inject synthetic anomalies
- CPU stress (stress-ng)
- Memory pressure
- Network delays/packet loss
- Rapid UE connects/disconnects
- Label: "anomaly"

# Train model
- Features: [cpu_usage, memory_usage, active_ues, session_rate, error_count]
- Algorithm: Isolation Forest (unsupervised)
- Validation: 80/20 split, test on new anomalies
```

**Success Criteria**:
- Detect 95%+ of CPU/memory anomalies within 30 seconds
- False positive rate < 5%
- Automatically remediate 80%+ of issues without human intervention

---

#### 2️⃣ **Predictive-Agent** (Load & Performance Forecasting)
**Problem to Solve**: Network overload during peak hours causes service degradation. Reactive scaling is too late.

**Solution**:
- Train **LSTM** or **Prophet** model on historical UE connection patterns
- Predict load 15-60 minutes ahead
- Trigger preemptive scaling before demand spikes

**Training Approach**:
```python
# Collect time-series data
- UE registration counts (every 5 min for 7 days)
- Session establishment rates
- Time features: hour_of_day, day_of_week, is_weekend

# Model training
- Algorithm: LSTM or Facebook Prophet
- Features: [active_ues_history, hour, day, external_events]
- Target: active_ues_next_15min

# Validation
- MAPE (Mean Absolute Percentage Error) < 15%
- Test on unseen weeks
```

**Success Criteria**:
- Predict load spikes with 85%+ accuracy
- Reduce peak-hour congestion by 50%
- Achieve 80%+ on-time preemptive scaling

---

### **Phase 2: Advanced Intelligence (Weeks 5-8)**

#### 3️⃣ **Experience-Agent** (Quality of Experience Monitor)
**Problem to Solve**: Operators don't know when users are experiencing poor service until complaints arrive.

**Solution**:
- Monitor QoE metrics (latency, jitter, packet loss, session drops)
- Classify user experience: excellent/good/fair/poor
- Trigger traffic prioritization or QoS adjustments

**Training Approach**:
```python
# Collect application-layer metrics
- Video streaming: buffering ratio, resolution drops
- Gaming: FPS, input lag
- Voice calls: MOS score, jitter

# Label data
- excellent: <10ms latency, 0% packet loss
- good: 10-50ms, <1% loss
- fair: 50-100ms, 1-3% loss
- poor: >100ms or >3% loss

# Train classifier
- Algorithm: Random Forest or XGBoost
- Features: [latency, jitter, packet_loss, throughput, ue_mobility]
```

**Success Criteria**:
- Detect poor QoE with 90%+ accuracy
- Improve user satisfaction scores by 30%
- Reduce complaint calls by 40%

---

#### 4️⃣ **INO-Agent** (Intent-based Network Orchestrator)
**Problem to Solve**: Network configuration requires deep technical knowledge. Operators want to express intent ("prioritize video traffic") without CLI commands.

**Solution**:
- Use **LLM** (GPT-4 or fine-tuned Llama) to parse natural language intents
- Translate intent to network policies
- Execute via Executor-Agent

**Training Approach**:
```python
# Create intent-policy dataset
intents = [
    "Prioritize video streaming for premium users",
    "Scale UPF when CPU exceeds 80%",
    "Block traffic from suspicious IPs"
]

policies = [
    {"action": "set_qos", "service": "video", "priority": "high", "users": "premium"},
    {"action": "scale", "component": "upf", "trigger": "cpu>80"},
    {"action": "block", "source": "blacklist_ips"}
]

# Fine-tune LLM
- Base model: Llama-3-8B or GPT-3.5
- Dataset: 500-1000 intent-policy pairs (telecom domain)
- Validation: BLEU score, policy correctness
```

**Success Criteria**:
- Parse 85%+ of natural language intents correctly
- Reduce configuration time from hours to minutes
- Enable non-expert operators to manage network

---

### **Phase 3: Orchestration & Explanation (Weeks 9-12)**

#### 5️⃣ **Coordinator-Agent** (Multi-Agent Orchestration)
**Problem to Solve**: Multiple agents taking conflicting actions (e.g., ADR scales up while Predictive scales down).

**Solution**:
- Implement **Multi-Agent Reinforcement Learning** (MARL)
- Coordinate actions from all agents
- Optimize for SLA compliance + cost efficiency

**Training Approach**:
```python
# RL Environment
- State: [all_network_metrics, agent_proposals]
- Action Space: [approve_action, reject_action, merge_actions]
- Reward: composite score
  * +10 for SLA met
  * -5 for SLA violation
  * -2 per unit cost (scaling)
  * +5 for user satisfaction

# Training
- Algorithm: PPO (Proximal Policy Optimization)
- 10,000+ episodes of simulated scenarios
- Validation: on real network for 7 days
```

**Success Criteria**:
- Zero conflicting actions
- 95%+ SLA compliance
- 20% reduction in operational costs

---

#### 6️⃣ **Executor-Agent** (Real-time Action Execution)
**Problem to Solve**: Actions from agents need to be safely executed on live infrastructure.

**Solution**:
- Implement safe action execution with rollback
- Integrate with Kubernetes, Open5GS APIs
- Validate actions before execution

**Implementation** (not ML-based):
```python
# Action execution framework
1. Validate action (syntax, permissions, feasibility)
2. Check safety constraints (max replicas, rate limits)
3. Execute with monitoring
4. Rollback if metrics degrade
5. Log all actions for audit
```

**Success Criteria**:
- 100% safe action execution
- <5 second action latency
- Zero service disruptions from automation

---

#### 7️⃣ **Explainability-Agent** (AI Decision Transparency)
**Problem to Solve**: Operators don't trust "black box" AI decisions.

**Solution**:
- Generate human-readable explanations for all agent actions
- Use **LIME** or **SHAP** for model interpretability
- Provide reasoning traces

**Training Approach**:
```python
# Explanation generation
For each agent decision:
1. Extract feature importance (SHAP values)
2. Generate natural language template
3. Fill with context

Example:
"ADR-Agent scaled UPF from 1 to 2 replicas because:
 - CPU usage reached 92% (threshold: 80%)
 - Active UEs increased by 15 in last 5 minutes
 - Historical data shows this pattern leads to service degradation
 - Expected outcome: CPU drops to 45%, latency improves by 30%"
```

**Success Criteria**:
- 90%+ operator satisfaction with explanations
- 100% of critical actions explained
- Audit trail for compliance

---

## 📊 Current System Status

**Available Data Sources**:
```bash
# Real-time metrics (updated every 5 seconds)
curl http://13.204.169.29:9998/metrics/real-time

# Response:
{
  "timestamp": "2025-10-03T...",
  "active_ues": 2,
  "active_sessions": 3,
  "cpu_usage": 4.5,
  "memory_usage": 56.2,
  "total_registrations": 6
}

# Historical data (Prometheus)
http://13.204.169.29:9999/api/v1/query_range?query=open5gs_amf_active_ues&start=...
```

**Synthetic Anomaly Injection**:
```bash
# Inject CPU spike
curl -X POST http://13.204.169.29:9998/anomaly/inject \
  -H "Content-Type: application/json" \
  -d '{"anomaly_type": "cpu_spike", "duration_seconds": 60, "intensity": 0.8}'

# Inject memory pressure
curl -X POST http://13.204.169.29:9998/anomaly/inject \
  -d '{"anomaly_type": "memory_pressure", "duration_seconds": 120}'

# Inject network delay
curl -X POST http://13.204.169.29:9998/anomaly/inject \
  -d '{"anomaly_type": "network_delay", "intensity": 0.5}'
```

---

## 🚀 Recommended Implementation Plan

### **Week 1-2: ADR-Agent (Start Here)**
```bash
# Day 1-2: Data collection
- Run 5G network normally for 48 hours
- Collect baseline metrics
- Export to CSV: baseline_data.csv

# Day 3-4: Synthetic anomaly generation
- Inject 20 CPU spikes (varying intensity)
- Inject 20 memory pressure events
- Inject 20 network delays
- Export: anomaly_data.csv

# Day 5-7: Model training
- Combine datasets (70% normal, 30% anomaly)
- Train Isolation Forest
- Validate on unseen data (80/20 split)
- Deploy to production

# Day 8-14: Real-world testing
- Run ADR-Agent live for 1 week
- Monitor false positives
- Fine-tune thresholds
- Measure remediation success rate
```

### **Week 3-4: Predictive-Agent**
```bash
# Collect 7 days of time-series data
- UE counts every 5 minutes
- Session establishment rates
- Time features (hour, day, weekend)

# Train LSTM model
- Input: last 12 time steps (1 hour)
- Output: next 3 time steps (15 min ahead)

# Deploy and validate
- Run for 1 week
- Measure prediction accuracy (MAPE)
- Test preemptive scaling
```

### **Week 5-6: Experience-Agent**
### **Week 7-8: INO-Agent**
### **Week 9-10: Coordinator-Agent**
### **Week 11: Executor-Agent**
### **Week 12: Explainability-Agent**

---

## 🎯 Final Project Deliverables

1. **7 Trained AI Agents** (production-ready)
2. **Training Datasets** (baseline + anomalies)
3. **Model Artifacts** (saved models, weights, configs)
4. **Performance Reports** (accuracy, latency, cost savings)
5. **Documentation** (training procedures, deployment guides)
6. **Live Demo** (agents running on real 5G network)

---

## 🔥 Ready to Start?

**Run this command to begin**:
```bash
# Start complete system
./startup_5g_complete.sh

# Verify everything is running
python3 demo_ai_agents.py

# Begin ADR-Agent training (Phase 1, Week 1)
./launch_adr_agent.sh
```

**Your first milestone**: 
- Train ADR-Agent to detect CPU/memory anomalies with 95%+ accuracy
- Deploy to production and achieve 80%+ auto-remediation success rate
- Complete in 2 weeks

---

**Let's build the world's first fully autonomous 5G network! 🚀**