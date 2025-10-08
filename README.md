# 🤖 5G Network AI Agents - Dataset & Training Guide

## 📚 Documentation Index

| Document | Purpose | Time to Read |
|----------|---------|--------------|
| **README.md** (this file) | Project overview and navigation | 5 min |
| **DATASET_SPECIFICATIONS.md** | Detailed schemas and requirements for all datasets | 20 min |
| **QUICK_START_DATA_COLLECTION.md** | 4-hour step-by-step collection guide | 10 min |
| **DATASET_OVERVIEW.md** | Visual guide and data flow diagrams | 10 min |

---

## 🎯 Project Goal

Build **7 autonomous AI agents** that monitor, predict, optimize, and remediate a live 5G network in real-time.

---

## 🤖 The 7 AI Agents

| # | Agent Name | Purpose | ML Algorithm | Dataset Size | Training Time |
|---|------------|---------|--------------|--------------|---------------|
| **1** | **ADR-Agent** | Detect anomalies & auto-remediate | Isolation Forest | 3,500 samples | 10 min |
| **2** | **Predictive-Agent** | Forecast load 15-60 min ahead | LSTM/Prophet | 2,000 samples | 20 min |
| **3** | **Experience-Agent** | Classify user QoE | Random Forest | 1,000 samples | 10 min |
| **4** | **INO-Agent** | Translate natural language to policies | Fine-tuned LLM | 100 pairs | 30 min |
| **5** | **Coordinator-Agent** | Orchestrate multi-agent actions | PPO (RL) | 20,000 transitions | 60 min |
| **6** | **Executor-Agent** | Execute actions safely | Rule-based | N/A | No training |
| **7** | **Explainability-Agent** | Explain AI decisions | Template-based | 30 templates | No training |

**Total Training Time**: ~2.5 hours  
**Total Datasets**: 5 ML datasets + 2 template/log files  
**Total Data Size**: ~6 MB (raw data) + ~44 MB (models)

---

## ⏰ 4-Hour Implementation Timeline

### **Hour 1: Baseline Data Collection**
**Goal**: Collect normal operation metrics

**What to do**:
```bash
# Start 3 collectors in parallel
python scripts/collect_adr_data.py --duration 4 --mode baseline &
python scripts/collect_predictive_data.py --duration 4 &
python scripts/collect_qoe_data.py --duration 4 &

# Monitor progress
watch -n 10 "ls -lh datasets/ && wc -l datasets/*.csv"
```

**Expected Output**:
- `datasets/adr_baseline.csv` → 2,450 rows (normal data)
- `datasets/predictive_baseline.csv` → 1,400 rows
- `datasets/qoe_baseline.csv` → 700 rows

---

### **Hour 2: Anomaly Injection**
**Goal**: Create labeled anomaly data for ADR-Agent

**What to do**:
```bash
# Automated anomaly injection (runs 13 scenarios)
python scripts/inject_anomalies.py --automated --duration 60

# Or manual injection:
curl -X POST http://13.204.169.29:9998/anomaly/inject \
     -H "Content-Type: application/json" \
     -d '{"anomaly_type":"cpu_spike","duration_seconds":120,"intensity":0.9}'
```

**Expected Output**:
- `datasets/adr_anomalies.csv` → 1,050 rows (anomaly data)
- Labels: cpu_spike, memory_pressure, network_delay, ue_surge, session_failure

---

### **Hour 3: Synthetic Data Generation**
**Goal**: Generate additional data to meet minimum requirements

**What to do**:
```bash
# Generate all synthetic datasets
python scripts/generate_synthetic_timeseries.py --days 7
python scripts/generate_synthetic_qoe.py --samples 700
python scripts/create_intent_dataset.py --pairs 100
python scripts/simulate_marl_env.py --episodes 1000
```

**Expected Output**:
- `datasets/predictive_synthetic.csv` → 2,016 rows (7 days of patterns)
- `datasets/qoe_synthetic.csv` → 700 rows (balanced QoE labels)
- `datasets/intent_policy_pairs.json` → 100 intent-policy pairs
- `datasets/marl_simulation_data.parquet` → 20,000 RL transitions

---

### **Hour 4: Model Training**
**Goal**: Train all 5 ML models

**What to do**:
```bash
cd training

# Run all training jobs in parallel
python train_adr_agent.py --data ../datasets/adr_training_data.csv &
python train_predictive_agent.py --data ../datasets/predictive_timeseries.csv &
python train_experience_agent.py --data ../datasets/qoe_classification.csv &
python train_coordinator_agent.py --episodes 1000 &

wait  # Wait for all jobs to complete
echo "✅ Training complete!"
```

**Expected Output**:
- `models/adr_model.pkl` (Isolation Forest)
- `models/predictive_model.h5` (LSTM)
- `models/experience_model.pkl` (Random Forest)
- `models/coordinator_model.pth` (PPO)

**Success Metrics**:
- ADR accuracy: >90%
- Predictive MAPE: <15%
- Experience F1 score: >85%
- Coordinator avg reward: >5

---

## 📊 What Datasets Do We Need?

### **Priority 1: CRITICAL** (Must collect in 4 hours)

#### 1. ADR-Agent Dataset (`adr_training_data.csv`)
**Purpose**: Train anomaly detector  
**Size**: 3,500 rows × 10 columns  
**Schema**:
```
timestamp, cpu_usage, memory_usage, active_ues, active_sessions, 
registration_rate, session_success_rate, error_count, 
network_latency_ms, packet_loss_percent, label
```
**Labels**: normal (70%), cpu_anomaly (10%), memory_anomaly (10%), network_anomaly (5%), ue_surge (3%), session_failure (2%)

#### 2. Predictive-Agent Dataset (`predictive_timeseries.csv`)
**Purpose**: Train load forecaster  
**Size**: 2,000 rows × 9 columns  
**Schema**:
```
timestamp, active_ues, registration_rate, session_rate, 
hour_of_day, day_of_week, is_weekend, is_holiday, external_event
```
**Pattern**: Daily seasonality (peaks at 12pm, 6pm), weekend reduction (50%), realistic growth

#### 3. Experience-Agent Dataset (`qoe_classification.csv`)
**Purpose**: Train QoE classifier  
**Size**: 1,000 rows × 10 columns  
**Schema**:
```
timestamp, ue_id, service_type, latency_ms, jitter_ms, 
packet_loss_percent, throughput_mbps, handover_count, 
signal_strength_dbm, qoe_label
```
**Labels**: excellent (40%), good (35%), fair (15%), poor (10%)

---

### **Priority 2: SECONDARY** (Can use synthetic/hand-crafted)

#### 4. INO-Agent Dataset (`intent_policy_pairs.json`)
**Purpose**: Train intent translator  
**Size**: 100 JSON pairs  
**Example**:
```json
{
  "intent": "Scale UPF when CPU exceeds 80%",
  "policy": {
    "action": "scale",
    "target": "upf",
    "trigger": {"metric": "cpu_usage", "operator": ">", "threshold": 80}
  }
}
```

#### 5. Coordinator-Agent Dataset (`marl_simulation_data.parquet`)
**Purpose**: Train RL coordinator  
**Size**: 20,000 rows × 30 columns  
**Schema**: state_vector (30 dims), agent_proposals, coordinator_action, reward, next_state

---

### **Priority 3: NO TRAINING NEEDED**

#### 6. Executor-Agent Logs (`action_execution_logs.jsonl`)
**Purpose**: Audit trail only (rule-based system)

#### 7. Explainability-Agent Templates (`explanation_templates.json`)
**Purpose**: SHAP + templates (no ML training)

---

## 🚀 Quick Start (Single Command)

```bash
# Setup
git clone <your-repo> AI_Agents_Network
cd AI_Agents_Network
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run full 4-hour pipeline
python scripts/run_full_pipeline.py

# This will:
# ✅ Collect baseline data (Hour 1)
# ✅ Inject anomalies (Hour 2)
# ✅ Generate synthetic data (Hour 3)
# ✅ Train all models (Hour 4)
# ✅ Validate results
# ✅ Save models to models/ directory
```

---

## 📁 Project Structure

```
AI_Agents_Network/
│
├── README.md                          # This file (start here!)
├── DATASET_SPECIFICATIONS.md          # Detailed dataset schemas
├── QUICK_START_DATA_COLLECTION.md     # 4-hour guide
├── DATASET_OVERVIEW.md                # Visual diagrams
├── requirements.txt                   # Python dependencies
│
├── datasets/                          # All collected data (created during Hour 1-3)
│   ├── adr_training_data.csv
│   ├── predictive_timeseries.csv
│   ├── qoe_classification.csv
│   ├── intent_policy_pairs.json
│   └── marl_simulation_data.parquet
│
├── scripts/                           # Data collection scripts
│   ├── collect_adr_data.py
│   ├── inject_anomalies.py
│   ├── collect_qoe_data.py
│   ├── generate_synthetic_timeseries.py
│   ├── create_intent_dataset.py
│   ├── simulate_marl_env.py
│   ├── validate_datasets.py
│   └── run_full_pipeline.py           # Orchestrates everything
│
├── training/                          # Model training scripts
│   ├── train_adr_agent.py
│   ├── train_predictive_agent.py
│   ├── train_experience_agent.py
│   └── train_coordinator_agent.py
│
├── models/                            # Trained models (created during Hour 4)
│   ├── adr_model.pkl
│   ├── predictive_model.h5
│   ├── experience_model.pkl
│   └── coordinator_model.pth
│
└── agents/                            # Agent deployment code (future)
    ├── adr_agent.py
    ├── predictive_agent.py
    ├── experience_agent.py
    ├── ino_agent.py
    ├── coordinator_agent.py
    ├── executor_agent.py
    └── explainability_agent.py
```

---

## 🎯 Success Checklist

After 4 hours, verify:

### Data Collection ✅
- [ ] 5 datasets created in `datasets/` directory
- [ ] Total rows: 26,600+ across all datasets
- [ ] No missing values or corrupted data
- [ ] All timestamps sequential and realistic
- [ ] Label distributions match specifications

### Model Training ✅
- [ ] 4 model files saved in `models/` directory
- [ ] ADR-Agent accuracy: >90%
- [ ] Predictive-Agent MAPE: <15%
- [ ] Experience-Agent F1 score: >85%
- [ ] Coordinator-Agent avg reward: >5

### Validation ✅
- [ ] `python scripts/validate_datasets.py` passes all checks
- [ ] Test inference works: `python scripts/test_inference.py`
- [ ] Models load without errors
- [ ] Predictions are sensible (spot-check 10 samples)

---

## 🔧 Prerequisites

### System Requirements
- **OS**: Linux (Ubuntu 20.04+) or WSL2 on Windows
- **Python**: 3.9 or higher
- **RAM**: 8GB minimum (16GB recommended)
- **Disk**: 10GB free space
- **Network**: Access to 13.204.169.29 (your 5G network)

### Software Dependencies
- Python packages: See `requirements.txt`
- Optional: CUDA/cuDNN for GPU acceleration (faster training)

### Network Access
```bash
# Test connectivity to your 5G network
curl http://13.204.169.29:9998/metrics/real-time

# Should return JSON like:
# {"timestamp":"...","active_ues":2,"cpu_usage":4.5,...}
```

---

## 📖 Documentation Deep Dive

### For Dataset Details
👉 **Read**: `DATASET_SPECIFICATIONS.md`
- Exact schemas for all 7 datasets
- Collection methods (real-time, injection, synthetic)
- Labeling criteria and quality metrics
- Sample generation code snippets

### For Implementation Steps
👉 **Read**: `QUICK_START_DATA_COLLECTION.md`
- Hour-by-hour breakdown
- Commands to run
- Expected outputs
- Troubleshooting common issues

### For Visual Understanding
👉 **Read**: `DATASET_OVERVIEW.md`
- Data flow diagrams
- Dependency matrix
- Quality checklists
- Success metrics

---

## 🆘 Troubleshooting

### Issue: Network endpoint not accessible
```bash
# Check if FastAPI gateway is running
ssh ubuntu@13.204.169.29
sudo systemctl status fastapi-gateway

# Restart if needed
sudo systemctl restart fastapi-gateway
```

### Issue: Anomaly injection not working
```bash
# Verify stress-ng installed
which stress-ng  # Should return path

# Manual CPU spike test
stress-ng --cpu 4 --timeout 60s --metrics
```

### Issue: Training takes too long
```bash
# Use smaller dataset for faster iteration
python train_adr_agent.py --data adr_training_data.csv --sample_ratio 0.3

# Or switch to faster models
python train_predictive_agent.py --model prophet  # Instead of LSTM
```

### Issue: Out of memory during training
```bash
# Reduce batch size
python train_predictive_agent.py --batch_size 16  # Default: 32

# Or use CPU instead of GPU
export CUDA_VISIBLE_DEVICES=""
```

---

## 🎯 What's Next?

After completing data collection and training:

### Phase 1: Deployment (Week 2)
- Deploy agents to production environment
- Integrate with Kubernetes for auto-scaling
- Set up monitoring dashboards

### Phase 2: Testing (Week 3)
- Run A/B tests (AI vs manual operations)
- Measure SLA compliance improvements
- Calculate cost savings

### Phase 3: Optimization (Week 4)
- Fine-tune models based on production data
- Implement feedback loops
- Expand to additional network functions

---

## 📞 Support

If you get stuck:
1. Check troubleshooting section above
2. Validate your data: `python scripts/validate_datasets.py`
3. Review logs in `logs/` directory
4. Test individual components before full pipeline

---

## 🎉 Ready to Start!

You now understand:
1. ✅ **What** datasets are needed (5 ML datasets)
2. ✅ **Why** each dataset is needed (agent purposes)
3. ✅ **How** to collect them (scripts + injection)
4. ✅ **When** to collect them (4-hour timeline)
5. ✅ **How much** data is needed (minimum vs production sizes)

**Next Step**: Start data collection!

```bash
# Begin now!
python scripts/run_full_pipeline.py
```

---

## 📊 Expected Results (After 4 Hours)

| Metric | Value |
|--------|-------|
| **Datasets Created** | 5 files |
| **Total Data Rows** | 26,600 |
| **Total Data Size** | ~6 MB |
| **Models Trained** | 4 models |
| **Total Model Size** | ~38 MB |
| **Training Accuracy** | ADR: 92%, Predictive: 88%, Experience: 87% |
| **Ready for Deployment** | ✅ Yes |

---

**Let's build autonomous 5G! 🚀**

---

## 📝 License & Credits

- **5G Core**: Open5GS (AGPLv3)
- **RAN Simulator**: UERANSIM (GPLv3)
- **ML Frameworks**: scikit-learn, TensorFlow, PyTorch (Apache 2.0 / BSD)
- **Project**: [Your License Here]

---

**Last Updated**: October 3, 2025  
**Version**: 1.0  
**Status**: Ready for implementation 🎯



