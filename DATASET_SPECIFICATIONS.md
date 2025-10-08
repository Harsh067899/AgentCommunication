# 📊 AI Agents Dataset Specifications

## Overview
This document defines the exact dataset requirements for training all 7 AI agents in the 5G Network Management System.

---

## 🎯 Dataset Priority Order (4-Hour Implementation)

### **CRITICAL PATH** (Must have - 70% of effort)
1. **ADR-Agent Dataset** - Anomaly detection (largest dataset)
2. **Predictive-Agent Dataset** - Time-series forecasting
3. **Experience-Agent Dataset** - QoE classification

### **SECONDARY** (Can use synthetic/rule-based initially - 30% of effort)
4. **INO-Agent Dataset** - Intent-policy pairs (can start with 50 examples)
5. **Coordinator-Agent Dataset** - RL environment (simulated)
6. **Executor-Agent** - No ML training needed (action logs for audit only)
7. **Explainability-Agent** - Uses outputs from other agents

---

# 1️⃣ ADR-Agent Dataset (Anomaly Detection & Remediation)

## Dataset Name: `adr_training_data.csv`

### Purpose
Train Isolation Forest to detect CPU, memory, and network anomalies in real-time 5G core.

### Schema
```csv
timestamp,cpu_usage,memory_usage,active_ues,active_sessions,registration_rate,session_success_rate,error_count,network_latency_ms,packet_loss_percent,label
2025-10-03T10:00:00Z,4.5,56.2,2,3,0.5,100.0,0,15.2,0.0,normal
2025-10-03T10:00:05Z,4.8,56.5,2,3,0.5,100.0,0,16.1,0.0,normal
2025-10-03T10:05:30Z,92.3,58.1,2,3,0.5,95.0,5,18.5,0.2,cpu_anomaly
2025-10-03T10:10:15Z,5.2,87.6,3,4,1.2,100.0,0,14.8,0.0,memory_anomaly
2025-10-03T10:15:00Z,6.1,57.3,2,3,0.5,78.0,12,250.3,5.5,network_anomaly
```

### Data Collection Requirements

| Metric | Source | Collection Interval | Normal Range | Anomaly Threshold |
|--------|--------|---------------------|--------------|-------------------|
| `cpu_usage` | FastAPI `/metrics/real-time` | 5 seconds | 0-70% | >80% |
| `memory_usage` | FastAPI `/metrics/real-time` | 5 seconds | 40-75% | >85% |
| `active_ues` | Prometheus `open5gs_amf_active_ues` | 5 seconds | 0-10 | >50 (sudden spike) |
| `active_sessions` | Custom exporter | 5 seconds | 0-15 | >50 |
| `registration_rate` | Derived (registrations/minute) | 1 minute | 0-5/min | >20/min |
| `session_success_rate` | Derived (successful/total * 100) | 1 minute | 95-100% | <80% |
| `error_count` | Open5GS logs | 1 minute | 0-2/min | >10/min |
| `network_latency_ms` | Ping to UPF | 5 seconds | 5-30ms | >100ms |
| `packet_loss_percent` | iperf3 tests | 30 seconds | 0-0.5% | >2% |

### Dataset Size Requirements

#### Minimum Viable Dataset (4-hour timeline)
- **Normal data**: 2,880 samples (4 hours × 720 samples/hour @ 5sec intervals)
- **Anomaly data**: 576 samples (20% anomaly ratio)
- **Total**: ~3,500 samples

#### Production-Grade Dataset (2-week timeline)
- **Normal data**: 100,000 samples (7 days of operation)
- **Anomaly data**: 20,000 samples (injected anomalies)
- **Total**: 120,000 samples

### Anomaly Types to Inject

```python
anomaly_scenarios = {
    "cpu_spike": {
        "description": "CPU usage >80% for 60+ seconds",
        "injection_method": "stress-ng --cpu 4 --timeout 60s",
        "target_samples": 150,
        "intensity_levels": [0.8, 0.9, 0.95]
    },
    "memory_pressure": {
        "description": "Memory usage >85% for 120+ seconds",
        "injection_method": "stress-ng --vm 2 --vm-bytes 1G --timeout 120s",
        "target_samples": 150,
        "intensity_levels": [0.85, 0.9, 0.95]
    },
    "network_delay": {
        "description": "Latency >100ms or packet loss >2%",
        "injection_method": "tc qdisc add dev eth0 root netem delay 100ms loss 5%",
        "target_samples": 150,
        "intensity_levels": ["50ms 2%", "100ms 5%", "200ms 10%"]
    },
    "ue_surge": {
        "description": "10+ UEs connect within 30 seconds",
        "injection_method": "UERANSIM nr-ue script (loop connect)",
        "target_samples": 76,
        "intensity_levels": [10, 20, 50]
    },
    "session_failure": {
        "description": "PDU session success rate <80%",
        "injection_method": "Misconfigure UPF routing",
        "target_samples": 50,
        "intensity_levels": ["80%", "60%", "40%"]
    }
}
```

### Label Distribution
- `normal`: 70% (2,450 samples)
- `cpu_anomaly`: 10% (350 samples)
- `memory_anomaly`: 10% (350 samples)
- `network_anomaly`: 5% (175 samples)
- `ue_surge_anomaly`: 3% (105 samples)
- `session_failure_anomaly`: 2% (70 samples)

### Collection Script Template
```python
# data_collector_adr.py
import requests
import pandas as pd
import time
from datetime import datetime

def collect_baseline_data(duration_hours=4):
    """Collect normal operation data"""
    data = []
    end_time = time.time() + (duration_hours * 3600)
    
    while time.time() < end_time:
        response = requests.get("http://13.204.169.29:9998/metrics/real-time")
        metrics = response.json()
        
        data.append({
            'timestamp': datetime.now().isoformat(),
            'cpu_usage': metrics['cpu_usage'],
            'memory_usage': metrics['memory_usage'],
            'active_ues': metrics['active_ues'],
            'active_sessions': metrics['active_sessions'],
            'registration_rate': calculate_rate('registrations'),
            'session_success_rate': calculate_success_rate(),
            'error_count': get_error_count(),
            'network_latency_ms': ping_upf(),
            'packet_loss_percent': measure_packet_loss(),
            'label': 'normal'
        })
        
        time.sleep(5)  # 5-second interval
    
    df = pd.DataFrame(data)
    df.to_csv('baseline_data.csv', index=False)
    return df

def inject_and_collect_anomaly(anomaly_type, duration_seconds=60):
    """Inject anomaly and collect data"""
    # Trigger anomaly
    requests.post(
        "http://13.204.169.29:9998/anomaly/inject",
        json={"anomaly_type": anomaly_type, "duration_seconds": duration_seconds}
    )
    
    # Collect data during anomaly
    data = []
    end_time = time.time() + duration_seconds
    while time.time() < end_time:
        # ... collect metrics (same as above)
        # label = f'{anomaly_type}_anomaly'
        time.sleep(5)
    
    return pd.DataFrame(data)
```

---

# 2️⃣ Predictive-Agent Dataset (Load & Performance Forecasting)

## Dataset Name: `predictive_timeseries_data.csv`

### Purpose
Train LSTM or Prophet model to forecast UE load 15-60 minutes ahead.

### Schema
```csv
timestamp,active_ues,registration_rate,session_rate,hour_of_day,day_of_week,is_weekend,is_holiday,external_event
2025-10-03T00:00:00Z,0,0.0,0.0,0,4,0,0,none
2025-10-03T00:05:00Z,0,0.0,0.0,0,4,0,0,none
2025-10-03T00:10:00Z,1,0.2,0.2,0,4,0,0,none
2025-10-03T09:00:00Z,5,1.0,1.2,9,4,0,0,none
2025-10-03T12:00:00Z,8,1.5,2.0,12,4,0,0,lunch_hour
2025-10-03T18:00:00Z,12,2.5,3.5,18,4,0,0,evening_peak
2025-10-03T23:00:00Z,3,0.5,0.8,23,4,0,0,none
```

### Data Collection Requirements

| Feature | Source | Interval | Purpose |
|---------|--------|----------|---------|
| `timestamp` | System clock | 5 minutes | Time index |
| `active_ues` | Prometheus | 5 minutes | Target variable |
| `registration_rate` | Derived | 5 minutes | Leading indicator |
| `session_rate` | Derived | 5 minutes | Leading indicator |
| `hour_of_day` | Derived from timestamp | - | Temporal pattern |
| `day_of_week` | Derived (0=Monday) | - | Weekly seasonality |
| `is_weekend` | Derived | - | Weekend pattern |
| `is_holiday` | Manual labeling | - | Special events |
| `external_event` | Manual labeling | - | Context (e.g., "lunch_hour") |

### Dataset Size Requirements

#### Minimum (4-hour timeline)
- **4 hours of data**: 48 samples (5-min intervals)
- **+ Synthetic patterns**: Generate 7 days (2,016 samples) using statistical models
- **Total**: ~2,000 samples

#### Production-Grade (2-week timeline)
- **7-14 days of real data**: 2,016-4,032 samples
- **Total**: 4,000+ samples

### Synthetic Data Generation (for 4-hour timeline)
```python
# synthetic_timeseries.py
import numpy as np
import pandas as pd

def generate_realistic_ue_pattern(days=7):
    """Generate synthetic UE connection pattern with daily/weekly seasonality"""
    timestamps = pd.date_range(start='2025-10-01', periods=days*288, freq='5T')
    
    # Base load (0-3 UEs)
    base_load = np.random.poisson(lam=1.5, size=len(timestamps))
    
    # Daily pattern (peak during 9am-6pm)
    hours = timestamps.hour
    daily_pattern = (
        (hours >= 9) & (hours <= 18)
    ).astype(int) * np.random.poisson(lam=5, size=len(timestamps))
    
    # Peak hours (12pm, 6pm)
    peak_pattern = (
        ((hours == 12) | (hours == 18))
    ).astype(int) * np.random.poisson(lam=3, size=len(timestamps))
    
    # Weekend reduction (-50%)
    is_weekend = timestamps.dayofweek.isin([5, 6]).astype(int)
    weekend_factor = 1 - (is_weekend * 0.5)
    
    # Combine patterns
    active_ues = (base_load + daily_pattern + peak_pattern) * weekend_factor
    active_ues = np.clip(active_ues, 0, 50).astype(int)
    
    df = pd.DataFrame({
        'timestamp': timestamps,
        'active_ues': active_ues,
        'hour_of_day': hours,
        'day_of_week': timestamps.dayofweek,
        'is_weekend': is_weekend
    })
    
    return df
```

### Training Data Structure
```python
# For LSTM: Sliding window approach
# Input: Last 12 time steps (1 hour)
# Output: Next 3 time steps (15 minutes)

X_train shape: (n_samples, 12, n_features)  # 12 time steps, multiple features
y_train shape: (n_samples, 3)  # Predict next 3 time steps (active_ues only)

# Example:
# X[0] = [ue_count at t-60min, t-55min, ..., t-5min]
# y[0] = [ue_count at t, t+5min, t+10min]
```

---

# 3️⃣ Experience-Agent Dataset (Quality of Experience)

## Dataset Name: `qoe_classification_data.csv`

### Purpose
Classify user experience quality based on network KPIs.

### Schema
```csv
timestamp,ue_id,service_type,latency_ms,jitter_ms,packet_loss_percent,throughput_mbps,handover_count,signal_strength_dbm,qoe_label
2025-10-03T10:00:00Z,imsi-001010000000001,video_streaming,12.5,2.1,0.0,25.5,0,-85,excellent
2025-10-03T10:01:00Z,imsi-001010000000002,web_browsing,35.2,5.3,0.5,15.2,0,-90,good
2025-10-03T10:02:00Z,imsi-001010000000003,video_call,95.8,15.2,2.8,8.3,1,-95,fair
2025-10-03T10:03:00Z,imsi-001010000000004,gaming,180.5,45.0,5.2,5.1,2,-100,poor
```

### QoE Classification Rules

| Label | Latency | Jitter | Packet Loss | Throughput | Description |
|-------|---------|--------|-------------|------------|-------------|
| **excellent** | <20ms | <5ms | <0.5% | >20 Mbps | Perfect experience |
| **good** | 20-50ms | 5-10ms | 0.5-1% | 10-20 Mbps | Satisfactory |
| **fair** | 50-100ms | 10-20ms | 1-3% | 5-10 Mbps | Noticeable degradation |
| **poor** | >100ms | >20ms | >3% | <5 Mbps | Service impaired |

### Service-Specific Weights
```python
service_weights = {
    "video_streaming": {
        "latency": 0.2,
        "jitter": 0.1,
        "packet_loss": 0.3,
        "throughput": 0.4  # Most important
    },
    "gaming": {
        "latency": 0.5,    # Most important
        "jitter": 0.3,
        "packet_loss": 0.15,
        "throughput": 0.05
    },
    "video_call": {
        "latency": 0.3,
        "jitter": 0.3,
        "packet_loss": 0.3,
        "throughput": 0.1
    },
    "web_browsing": {
        "latency": 0.4,
        "jitter": 0.1,
        "packet_loss": 0.2,
        "throughput": 0.3
    }
}
```

### Dataset Size Requirements

#### Minimum (4-hour timeline)
- **Per UE**: 100 measurements (over 4 hours)
- **3 UEs**: 300 samples
- **+ Synthetic data**: Generate 700 samples with varying conditions
- **Total**: 1,000 samples

#### Production-Grade
- **10 UEs × 7 days**: 10,080 samples
- **Total**: 10,000+ samples

### Label Distribution
- `excellent`: 40% (400 samples)
- `good`: 35% (350 samples)
- `fair`: 15% (150 samples)
- `poor`: 10% (100 samples)

### Synthetic QoE Generation
```python
# synthetic_qoe.py
def generate_qoe_sample(label):
    """Generate synthetic QoE sample for given label"""
    
    if label == 'excellent':
        return {
            'latency_ms': np.random.uniform(5, 20),
            'jitter_ms': np.random.uniform(1, 5),
            'packet_loss_percent': np.random.uniform(0, 0.5),
            'throughput_mbps': np.random.uniform(20, 50),
            'qoe_label': 'excellent'
        }
    elif label == 'good':
        return {
            'latency_ms': np.random.uniform(20, 50),
            'jitter_ms': np.random.uniform(5, 10),
            'packet_loss_percent': np.random.uniform(0.5, 1),
            'throughput_mbps': np.random.uniform(10, 20),
            'qoe_label': 'good'
        }
    # ... similar for 'fair' and 'poor'
```

---

# 4️⃣ INO-Agent Dataset (Intent-based Network Orchestration)

## Dataset Name: `intent_policy_pairs.json`

### Purpose
Train LLM to translate natural language intents into executable network policies.

### Schema
```json
[
    {
        "id": 1,
        "intent": "Prioritize video streaming traffic for premium users",
        "policy": {
            "action": "set_qos",
            "target": "upf",
            "service_type": "video_streaming",
            "user_group": "premium",
            "priority": "high",
            "qos_params": {
                "qci": 5,
                "arp_priority": 2,
                "guaranteed_bitrate": "10Mbps"
            }
        },
        "context": "business_hours",
        "constraints": ["maintain_sla", "cost_under_budget"]
    },
    {
        "id": 2,
        "intent": "Scale UPF when CPU exceeds 80% for more than 2 minutes",
        "policy": {
            "action": "scale",
            "target": "upf",
            "trigger": {
                "metric": "cpu_usage",
                "operator": ">",
                "threshold": 80,
                "duration_seconds": 120
            },
            "scale_action": {
                "type": "horizontal",
                "replicas": "+1",
                "max_replicas": 5
            }
        },
        "context": "auto_remediation",
        "constraints": ["max_cost_5usd_per_hour"]
    },
    {
        "id": 3,
        "intent": "Block traffic from IP 192.168.1.50 due to suspicious activity",
        "policy": {
            "action": "block_traffic",
            "target": "upf",
            "source_ip": "192.168.1.50",
            "duration": "1hour",
            "reason": "security_threat"
        },
        "context": "security_incident",
        "constraints": []
    }
]
```

### Dataset Categories

| Category | Intent Examples | Target Samples |
|----------|----------------|----------------|
| **QoS Management** | "Prioritize X traffic", "Limit bandwidth for Y" | 15 |
| **Scaling** | "Scale X when Y", "Reduce replicas if Z" | 15 |
| **Security** | "Block traffic from X", "Allow only Y" | 10 |
| **Routing** | "Route X traffic through Y", "Load balance Z" | 10 |
| **Monitoring** | "Alert when X exceeds Y", "Send report every Z" | 10 |

### Dataset Size Requirements

#### Minimum (4-hour timeline)
- **60 intent-policy pairs** (hand-crafted)
- **+ 40 variations** (paraphrased intents)
- **Total**: 100 pairs

#### Production-Grade
- **500-1,000 pairs** (covering all telecom scenarios)

### Example Intent Variations
```json
[
    {
        "intent_variations": [
            "Scale UPF when CPU is high",
            "Increase UPF replicas if CPU usage goes above 80%",
            "Auto-scale UPF based on CPU load",
            "Add more UPF instances when system is under heavy CPU load"
        ],
        "canonical_policy": {
            "action": "scale",
            "target": "upf",
            "trigger": "cpu>80",
            "scale_type": "horizontal"
        }
    }
]
```

### Fine-Tuning Approach
```python
# For Llama-3-8B or GPT-3.5
training_format = {
    "messages": [
        {
            "role": "system",
            "content": "You are a 5G network orchestration assistant. Convert natural language intents into structured network policies."
        },
        {
            "role": "user",
            "content": "Prioritize video streaming traffic for premium users"
        },
        {
            "role": "assistant",
            "content": '{"action": "set_qos", "service_type": "video_streaming", "user_group": "premium", "priority": "high"}'
        }
    ]
}
```

---

# 5️⃣ Coordinator-Agent Dataset (Multi-Agent RL)

## Dataset Name: `marl_experience_replay.parquet`

### Purpose
Train RL agent to coordinate actions from multiple AI agents.

### Schema
```python
# Experience replay buffer
episode_id,step,state_vector,agent_proposals,coordinator_action,reward,next_state_vector,done
1,0,[4.5,56.2,2,3,...],[{'agent':'ADR','action':'scale_upf'}],approve,8.5,[5.1,57.0,2,3,...],False
1,1,[5.1,57.0,2,3,...],[{'agent':'Predictive','action':'scale_upf'}],reject,-2.0,[5.1,57.0,2,3,...],False
1,2,[4.8,56.5,2,3,...],[],no_action,0.0,[4.9,56.6,2,3,...],False
```

### State Vector (30 dimensions)
```python
state_vector = [
    # Network metrics (10)
    cpu_usage, memory_usage, active_ues, active_sessions, error_rate,
    latency_p50, latency_p95, throughput, packet_loss, session_success_rate,
    
    # Agent proposals (10)
    adr_proposal_score, predictive_proposal_score, experience_proposal_score,
    adr_action_type, predictive_action_type, experience_action_type,
    proposed_cost, proposed_impact, conflict_detected, urgency_level,
    
    # Context (10)
    current_hour, day_of_week, is_peak_hour, sla_compliance_last_hour,
    budget_remaining, recent_action_count, system_stability_score,
    avg_qoe_last_5min, pending_alerts, operator_override_active
]
```

### Action Space
```python
actions = [
    "approve_all",         # Execute all proposed actions
    "approve_adr",         # Execute only ADR proposal
    "approve_predictive",  # Execute only Predictive proposal
    "approve_experience",  # Execute only Experience proposal
    "merge_proposals",     # Combine compatible actions
    "reject_all",          # Wait and observe
    "escalate_to_human"    # Alert operator
]
```

### Reward Function
```python
def calculate_reward(state_before, action, state_after):
    reward = 0
    
    # SLA compliance (+10 if met, -10 if violated)
    if state_after['sla_compliance'] >= 0.95:
        reward += 10
    else:
        reward -= 10
    
    # Cost efficiency (-1 per unit cost)
    reward -= action['cost']
    
    # User satisfaction (+5 if QoE improved)
    if state_after['avg_qoe'] > state_before['avg_qoe']:
        reward += 5
    
    # System stability (+3 if no alerts triggered)
    if state_after['alert_count'] == 0:
        reward += 3
    
    # Conflict penalty (-5 if action caused conflicts)
    if action_caused_conflict(action):
        reward -= 5
    
    return reward
```

### Dataset Size Requirements

#### Minimum (4-hour timeline - Use Simulation)
- **1,000 episodes** (simulated scenarios)
- **Avg 20 steps per episode**
- **Total**: 20,000 transitions

#### Production-Grade
- **10,000 episodes** (mix of simulated + real)
- **Total**: 200,000+ transitions

### Simulation Environment
```python
# For 4-hour timeline: Use simplified simulator
class NetworkSimulator:
    def __init__(self):
        self.state = self.reset()
    
    def reset(self):
        return {
            'cpu': random.uniform(30, 50),
            'memory': random.uniform(50, 70),
            'active_ues': random.randint(1, 5)
        }
    
    def step(self, action):
        # Simple physics model
        if action == 'scale_upf':
            self.state['cpu'] *= 0.5  # CPU drops after scaling
            cost = 2.0
        
        reward = self.calculate_reward(action, cost)
        done = (self.step_count > 50)
        
        return self.state, reward, done
```

---

# 6️⃣ Executor-Agent Dataset (Action Execution Logs)

## Dataset Name: `action_execution_logs.jsonl`

### Purpose
Audit trail for all executed actions (not used for ML training, but for monitoring and rollback).

### Schema
```json
{
    "log_id": "exec_20251003_100523_001",
    "timestamp": "2025-10-03T10:05:23Z",
    "source_agent": "ADR-Agent",
    "action_type": "scale_upf",
    "action_details": {
        "target": "upf",
        "replicas_before": 1,
        "replicas_after": 2,
        "trigger_reason": "cpu_usage=92%"
    },
    "validation_result": "passed",
    "execution_status": "success",
    "execution_duration_ms": 4523,
    "rollback_triggered": false,
    "metrics_before": {
        "cpu": 92.3,
        "memory": 58.1,
        "active_ues": 2
    },
    "metrics_after": {
        "cpu": 45.2,
        "memory": 60.5,
        "active_ues": 2
    },
    "cost_usd": 0.50,
    "operator_notified": true
}
```

### Collection Method
- **Real-time logging**: Every action executed by any agent
- **No ML training needed**: Rule-based system
- **Dataset size**: Grows continuously (1 entry per action)

---

# 7️⃣ Explainability-Agent Dataset (Explanation Templates)

## Dataset Name: `explanation_templates.json`

### Purpose
Generate human-readable explanations for agent decisions using SHAP values + templates.

### Schema
```json
[
    {
        "agent": "ADR-Agent",
        "action": "scale_upf",
        "template": "ADR-Agent scaled {target} from {replicas_before} to {replicas_after} replicas because:\n- {top_feature_1} reached {value_1} ({threshold_1} threshold)\n- {top_feature_2} increased by {change_2} in last {time_window}\n- Historical data shows this pattern leads to {expected_issue}\n- Expected outcome: {metric_1} drops to {predicted_value_1}, {metric_2} improves by {improvement_2}",
        "shap_features": ["cpu_usage", "active_ues", "error_rate"]
    },
    {
        "agent": "Predictive-Agent",
        "action": "preemptive_scale",
        "template": "Predictive-Agent recommends scaling {target} NOW because:\n- Forecast shows {metric} will reach {predicted_value} in {time_ahead}\n- Current trend: {trend_description}\n- Confidence: {confidence_percent}%\n- Scaling now prevents: {prevented_issues}\n- Cost of scaling now: {cost_now} vs later: {cost_later}",
        "shap_features": ["hour_of_day", "historical_pattern", "recent_trend"]
    }
]
```

### Explanation Generation Flow
```python
# 1. Get SHAP values from trained model
shap_values = explainer.shap_values(input_features)

# 2. Identify top 3 contributing features
top_features = np.argsort(np.abs(shap_values))[-3:]

# 3. Fill template with values
explanation = template.format(
    target="UPF",
    replicas_before=1,
    replicas_after=2,
    top_feature_1="CPU usage",
    value_1="92%",
    threshold_1="80%",
    # ... other values
)

# Output:
# "ADR-Agent scaled UPF from 1 to 2 replicas because:
#  - CPU usage reached 92% (80% threshold)
#  - Active UEs increased by 15 in last 5 minutes
#  - Historical data shows this pattern leads to service degradation
#  - Expected outcome: CPU drops to 45%, latency improves by 30%"
```

### Dataset Size
- **20-30 templates** (covering all agent × action combinations)
- **No training needed**: Template-based system with dynamic values

---

# 📦 Dataset Summary Table

| Agent | Dataset Name | Size (Minimum) | Size (Production) | Collection Time | Training Time |
|-------|--------------|----------------|-------------------|-----------------|---------------|
| **ADR-Agent** | `adr_training_data.csv` | 3,500 samples | 120,000 | 4 hours | 10 min |
| **Predictive-Agent** | `predictive_timeseries_data.csv` | 2,000 samples | 4,000 | 4 hours (+ synthetic) | 20 min |
| **Experience-Agent** | `qoe_classification_data.csv` | 1,000 samples | 10,000 | 4 hours (+ synthetic) | 10 min |
| **INO-Agent** | `intent_policy_pairs.json` | 100 pairs | 1,000 | Hand-crafted (2 hours) | 30 min (fine-tuning) |
| **Coordinator-Agent** | `marl_experience_replay.parquet` | 20,000 transitions | 200,000 | Simulated (1 hour) | 60 min |
| **Executor-Agent** | `action_execution_logs.jsonl` | N/A (logs only) | N/A | Real-time | No training |
| **Explainability-Agent** | `explanation_templates.json` | 30 templates | 30 | Hand-crafted (30 min) | No training |

---

# 🚀 4-Hour Data Collection Plan

## Hour 1: Setup & Baseline Collection (ADR + Predictive + Experience)
```bash
# Start all collectors in parallel
python data_collector_adr.py --duration 4 --output baseline_data.csv &
python data_collector_predictive.py --duration 4 --output timeseries_data.csv &
python data_collector_qoe.py --duration 4 --output qoe_data.csv &
```

## Hour 2: Anomaly Injection (ADR)
```bash
# Inject 5 CPU spikes (12 min each)
for i in {1..5}; do
    curl -X POST http://13.204.169.29:9998/anomaly/inject \
         -d '{"anomaly_type":"cpu_spike","duration_seconds":120}'
    sleep 600  # 10 min between injections
done

# Inject 3 memory pressure events (20 min each)
for i in {1..3}; do
    curl -X POST http://13.204.169.29:9998/anomaly/inject \
         -d '{"anomaly_type":"memory_pressure","duration_seconds":240}'
    sleep 1200
done
```

## Hour 3: Synthetic Data Generation
```bash
# Generate synthetic patterns for Predictive-Agent
python generate_synthetic_timeseries.py --days 7 --output synthetic_timeseries.csv

# Generate synthetic QoE samples
python generate_synthetic_qoe.py --samples 700 --output synthetic_qoe.csv

# Create intent-policy pairs
python create_intent_dataset.py --pairs 100 --output intent_policy_pairs.json
```

## Hour 4: Model Training
```bash
# Train all models in parallel
python train_adr_agent.py --data adr_training_data.csv --output models/adr_model.pkl &
python train_predictive_agent.py --data predictive_timeseries_data.csv --output models/predictive_model.h5 &
python train_experience_agent.py --data qoe_classification_data.csv --output models/experience_model.pkl &
python train_coordinator_agent.py --episodes 1000 --output models/coordinator_model.pth &

# Wait for all training jobs
wait
echo "All models trained successfully!"
```

---

# 📊 Data Quality Checklist

Before training, verify:

- [ ] **ADR Dataset**: At least 70% normal, 30% anomaly samples
- [ ] **Predictive Dataset**: No missing timestamps, covers all hours of day
- [ ] **Experience Dataset**: Balanced distribution (not 90% excellent)
- [ ] **Intent Dataset**: Each intent has valid JSON policy
- [ ] **No missing values**: Check for NaN, null, empty strings
- [ ] **Realistic ranges**: CPU 0-100%, latency >0, etc.
- [ ] **Timestamp ordering**: All datasets sorted chronologically
- [ ] **Label accuracy**: Manually verify 10 random samples per dataset

---

# 🎯 Next Steps

After reviewing this document:

1. **Confirm datasets needed**: Which agents to prioritize?
2. **Start data collection**: Run baseline collectors for 4 hours
3. **Review synthetic data**: Approve or modify generation scripts
4. **Prepare training scripts**: Set up Python environment

**Ready to proceed?** I'll generate the data collection scripts next! 🚀



