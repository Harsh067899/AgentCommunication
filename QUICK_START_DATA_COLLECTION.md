# 🚀 Quick Start: 4-Hour Data Collection Guide

## 📊 What Datasets We Need (Priority Order)

### **🔴 CRITICAL** - Must collect in 4 hours
1. **ADR-Agent** (Anomaly Detection) - 3,500 samples
2. **Predictive-Agent** (Load Forecasting) - 2,000 samples  
3. **Experience-Agent** (QoE Classification) - 1,000 samples

### **🟡 SECONDARY** - Use synthetic/hand-crafted
4. **INO-Agent** (Intent Translation) - 100 examples
5. **Coordinator-Agent** (RL Coordination) - Simulated

### **🟢 NO TRAINING NEEDED**
6. **Executor-Agent** - Just logging
7. **Explainability-Agent** - Template-based

---

## 📁 File Structure (What We'll Create)

```
AI_Agents_Network/
│
├── datasets/                          # All collected data
│   ├── adr_training_data.csv         # ADR-Agent dataset
│   ├── predictive_timeseries.csv     # Predictive-Agent dataset
│   ├── qoe_classification.csv        # Experience-Agent dataset
│   ├── intent_policy_pairs.json      # INO-Agent dataset
│   └── marl_simulation_data.parquet  # Coordinator-Agent dataset
│
├── scripts/                           # Data collection scripts
│   ├── collect_adr_data.py           # Real-time metrics collector
│   ├── inject_anomalies.py           # Anomaly injection automation
│   ├── collect_qoe_data.py           # QoE metrics collector
│   ├── generate_synthetic_timeseries.py  # Synthetic time-series
│   ├── create_intent_dataset.py      # Hand-crafted intent pairs
│   └── simulate_marl_env.py          # RL environment simulator
│
├── models/                            # Trained models (after Hour 4)
│   ├── adr_model.pkl
│   ├── predictive_model.h5
│   ├── experience_model.pkl
│   └── coordinator_model.pth
│
└── training/                          # Training scripts
    ├── train_adr_agent.py
    ├── train_predictive_agent.py
    ├── train_experience_agent.py
    └── train_coordinator_agent.py
```

---

## ⏰ 4-Hour Timeline

### **Hour 1: Baseline Data Collection** (00:00 - 01:00)
**Goal**: Collect normal operation metrics for all agents

```bash
# Terminal 1: ADR baseline
python scripts/collect_adr_data.py --duration 4 --mode baseline

# Terminal 2: Predictive baseline
python scripts/collect_predictive_data.py --duration 4

# Terminal 3: QoE baseline  
python scripts/collect_qoe_data.py --duration 4 --ues 3
```

**Expected Output**:
- `datasets/adr_baseline.csv` - 2,450 samples (70% of target)
- `datasets/predictive_baseline.csv` - 1,400 samples
- `datasets/qoe_baseline.csv` - 700 samples

---

### **Hour 2: Anomaly Injection** (01:00 - 02:00)
**Goal**: Inject 5 types of anomalies for ADR training

```bash
python scripts/inject_anomalies.py --schedule automated --duration 60
```

**Anomaly Schedule**:
- `00:00-12:00` → CPU spike #1 (intensity 0.8)
- `12:00-24:00` → Memory pressure #1 (intensity 0.85)
- `24:00-36:00` → Network delay #1 (100ms, 5% loss)
- `36:00-48:00` → UE surge #1 (10 UEs in 30 sec)
- `48:00-60:00` → CPU spike #2 (intensity 0.9)

**Expected Output**:
- `datasets/adr_anomalies.csv` - 1,050 samples (30% of target)

---

### **Hour 3: Synthetic Data Generation** (02:00 - 03:00)
**Goal**: Generate additional data to meet minimum requirements

```bash
# Generate 7 days of realistic UE connection patterns
python scripts/generate_synthetic_timeseries.py \
    --days 7 \
    --output datasets/predictive_synthetic.csv

# Generate QoE samples with varying conditions
python scripts/generate_synthetic_qoe.py \
    --samples 700 \
    --distribution excellent:0.4,good:0.35,fair:0.15,poor:0.1 \
    --output datasets/qoe_synthetic.csv

# Create intent-policy pairs (hand-crafted + variations)
python scripts/create_intent_dataset.py \
    --base_intents 20 \
    --variations 5 \
    --output datasets/intent_policy_pairs.json

# Simulate RL environment (1,000 episodes)
python scripts/simulate_marl_env.py \
    --episodes 1000 \
    --steps_per_episode 20 \
    --output datasets/marl_simulation_data.parquet
```

**Expected Output**:
- `predictive_synthetic.csv` - 2,016 samples (7 days × 288 samples/day)
- `qoe_synthetic.csv` - 700 samples
- `intent_policy_pairs.json` - 100 pairs
- `marl_simulation_data.parquet` - 20,000 transitions

---

### **Hour 4: Model Training** (03:00 - 04:00)
**Goal**: Train all 5 ML models

```bash
# Run all training jobs in parallel (GPU recommended)
cd training

# ADR-Agent: Isolation Forest (10 min)
python train_adr_agent.py \
    --data ../datasets/adr_training_data.csv \
    --model isolation_forest \
    --output ../models/adr_model.pkl &

# Predictive-Agent: LSTM (20 min)
python train_predictive_agent.py \
    --data ../datasets/predictive_timeseries.csv \
    --model lstm \
    --epochs 50 \
    --output ../models/predictive_model.h5 &

# Experience-Agent: Random Forest (10 min)
python train_experience_agent.py \
    --data ../datasets/qoe_classification.csv \
    --model random_forest \
    --output ../models/experience_model.pkl &

# Coordinator-Agent: PPO (30 min)
python train_coordinator_agent.py \
    --data ../datasets/marl_simulation_data.parquet \
    --algorithm ppo \
    --episodes 1000 \
    --output ../models/coordinator_model.pth &

# Wait for all jobs to complete
wait
echo "✅ All models trained!"
```

---

## 📋 Dataset Specifications Summary

| Dataset | Rows | Columns | Size (MB) | Collection Method |
|---------|------|---------|-----------|-------------------|
| `adr_training_data.csv` | 3,500 | 10 | ~0.5 | Real + Injection |
| `predictive_timeseries.csv` | 2,000 | 9 | ~0.3 | Real + Synthetic |
| `qoe_classification.csv` | 1,000 | 10 | ~0.2 | Real + Synthetic |
| `intent_policy_pairs.json` | 100 | 6 | ~0.05 | Hand-crafted |
| `marl_simulation_data.parquet` | 20,000 | 30 | ~5.0 | Simulated |
| **TOTAL** | **26,600** | - | **~6 MB** | - |

---

## 🎯 Success Criteria Checklist

After 4 hours, verify:

### ADR Dataset (`adr_training_data.csv`)
- [ ] Total samples: 3,500+
- [ ] Label distribution: 70% normal, 30% anomaly
- [ ] All 10 features present (no missing values)
- [ ] Anomaly types: cpu_spike, memory_pressure, network_delay, ue_surge, session_failure
- [ ] Time range: 4+ hours

### Predictive Dataset (`predictive_timeseries.csv`)
- [ ] Total samples: 2,000+
- [ ] Covers all 24 hours (hourly patterns)
- [ ] Includes weekday + weekend patterns
- [ ] active_ues range: 0-50
- [ ] No missing timestamps

### Experience Dataset (`qoe_classification.csv`)
- [ ] Total samples: 1,000+
- [ ] Label distribution: excellent (40%), good (35%), fair (15%), poor (10%)
- [ ] Multiple service types: video, gaming, web, voice
- [ ] Realistic QoE ranges (latency 5-200ms, etc.)

### Intent Dataset (`intent_policy_pairs.json`)
- [ ] Total pairs: 100+
- [ ] Categories: QoS (15), Scaling (15), Security (10), Routing (10), Monitoring (10)
- [ ] Each intent has valid JSON policy
- [ ] Intent variations (5 per base intent)

### MARL Dataset (`marl_simulation_data.parquet`)
- [ ] Total transitions: 20,000+
- [ ] Episodes: 1,000+
- [ ] State vector: 30 dimensions
- [ ] Reward range: -50 to +50
- [ ] Action distribution: balanced across all actions

---

## 🔧 Environment Setup (5 minutes)

```bash
# Create project structure
mkdir -p AI_Agents_Network/{datasets,scripts,models,training}
cd AI_Agents_Network

# Create Python virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**requirements.txt**:
```txt
pandas==2.1.0
numpy==1.24.3
scikit-learn==1.3.0
tensorflow==2.13.0  # For LSTM
torch==2.0.1        # For RL
prophet==1.1.4      # Alternative to LSTM
requests==2.31.0
pyarrow==13.0.0     # For Parquet
matplotlib==3.7.2
seaborn==0.12.2
shap==0.42.1        # For explainability
lime==0.2.0.1       # For explainability
```

---

## 🚨 Common Issues & Solutions

### Issue 1: Network Endpoint Not Accessible
```bash
# Test connectivity
curl http://13.204.169.29:9998/metrics/real-time

# If fails:
# 1. Check EC2 security group allows inbound on port 9998
# 2. Verify FastAPI gateway is running
# 3. Check firewall rules
```

### Issue 2: Not Enough Anomalies Collected
```bash
# Manually inject more anomalies
for i in {1..10}; do
    curl -X POST http://13.204.169.29:9998/anomaly/inject \
         -H "Content-Type: application/json" \
         -d '{"anomaly_type":"cpu_spike","duration_seconds":120,"intensity":0.9}'
    sleep 300  # 5 min between injections
done
```

### Issue 3: Synthetic Data Looks Unrealistic
```python
# Adjust generation parameters in generate_synthetic_timeseries.py
base_load_lambda = 1.5  # Increase for more UEs
peak_hours = [9, 12, 18]  # Adjust peak times
weekend_reduction = 0.5  # 50% less traffic on weekends
```

### Issue 4: Training Takes Too Long
```bash
# Reduce dataset size for faster iteration
python train_adr_agent.py --data adr_training_data.csv --sample_ratio 0.5

# Or use smaller models
python train_predictive_agent.py --model prophet  # Faster than LSTM
```

---

## 📞 What's Next?

After completing data collection:

1. **Verify data quality** (run `python scripts/validate_datasets.py`)
2. **Train models** (4th hour)
3. **Evaluate performance** (accuracy, precision, recall)
4. **Deploy agents** (integrate with live 5G network)
5. **Monitor in production** (track real-world performance)

---

## 🎯 Ready to Start?

Run this single command to begin:

```bash
# One-command data collection (runs all collectors in parallel)
python scripts/run_all_collectors.py --duration 4 --full-pipeline
```

This will:
1. ✅ Collect baseline data (Hour 1)
2. ✅ Inject anomalies (Hour 2)
3. ✅ Generate synthetic data (Hour 3)
4. ✅ Train all models (Hour 4)
5. ✅ Validate and save models

**Total time**: 4 hours  
**Output**: 5 trained AI agents ready for deployment

---

**Let's build this! 🚀** Next step: I'll create the actual data collection scripts.



