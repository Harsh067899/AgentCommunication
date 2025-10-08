# 📊 AI Agents Dataset Overview - Visual Guide

## 🎯 The Big Picture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        5G NETWORK (Live Data Source)                     │
│  Open5GS (AMF, SMF, UPF...) + UERANSIM (gNB, UEs) + Prometheus          │
└─────────────────────────────────────────────────────────────────────────┘
                                      │
                        ┌─────────────┴─────────────┐
                        │   FastAPI Gateway         │
                        │   (13.204.169.29:9998)    │
                        └─────────────┬─────────────┘
                                      │
        ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┻━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
        ┃              DATA COLLECTION (Hours 1-3)                    ┃
        ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
                                      │
        ┌─────────────────────────────┼─────────────────────────────────┐
        │                             │                                 │
   ┌────▼────┐                  ┌────▼────┐                      ┌────▼────┐
   │Real-Time│                  │Anomaly  │                      │Synthetic│
   │ Metrics │                  │Injection│                      │   Data  │
   │  (API)  │                  │ (Stress)│                      │(Scripts)│
   └────┬────┘                  └────┬────┘                      └────┬────┘
        │                             │                                │
        └─────────────────────────────┴────────────────────────────────┘
                                      │
        ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┻━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
        ┃                    5 DATASETS CREATED                       ┃
        ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
                                      │
        ┌─────────────────────────────┼─────────────────────────────────┐
        │                             │                                 │
   ┌────▼─────┐  ┌────▼─────┐  ┌────▼─────┐  ┌────▼────┐  ┌────▼────┐
   │   ADR    │  │Predictive│  │Experience│  │   INO   │  │Coordin- │
   │ Dataset  │  │ Dataset  │  │ Dataset  │  │ Dataset │  │  ator   │
   │(3500 x10)│  │(2000 x 9)│  │(1000 x10)│  │(100 JSON)│  │(20K x30)│
   └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬────┘  └────┬────┘
        │             │              │             │             │
        │             │              │             │             │
   ┌────▼─────┐  ┌───▼──────┐  ┌───▼──────┐  ┌───▼─────┐  ┌───▼─────┐
   │Isolation │  │   LSTM   │  │  Random  │  │  Llama  │  │   PPO   │
   │  Forest  │  │ Prophet  │  │  Forest  │  │   Fine  │  │   RL    │
   │  Model   │  │  Model   │  │  Model   │  │  Tune   │  │  Model  │
   └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬────┘  └────┬────┘
        │             │              │             │             │
        │             │              │             │             │
   ┌────▼─────┐  ┌───▼──────┐  ┌───▼──────┐  ┌───▼─────┐  ┌───▼─────┐
   │   ADR    │  │Predictive│  │Experience│  │   INO   │  │Coordin- │
   │  Agent   │  │  Agent   │  │  Agent   │  │  Agent  │  │  ator   │
   │ (Deploy) │  │ (Deploy) │  │ (Deploy) │  │(Deploy) │  │ (Deploy)│
   └──────────┘  └──────────┘  └──────────┘  └─────────┘  └─────────┘
        │             │              │             │             │
        └─────────────┴──────────────┴─────────────┴─────────────┘
                                      │
                        ┌─────────────▼─────────────┐
                        │   EXECUTOR AGENT          │
                        │   (Action Execution)      │
                        └─────────────┬─────────────┘
                                      │
                        ┌─────────────▼─────────────┐
                        │ EXPLAINABILITY AGENT      │
                        │ (Human-Readable Output)   │
                        └───────────────────────────┘
```

---

## 📊 Dataset Dependency Matrix

| Agent | Primary Dataset | Secondary Data | External Dependencies | Output |
|-------|----------------|----------------|----------------------|---------|
| **1. ADR-Agent** | `adr_training_data.csv` | Prometheus history | stress-ng, tc (Linux tools) | Binary classifier (normal/anomaly) |
| **2. Predictive-Agent** | `predictive_timeseries.csv` | Calendar data | None (can use synthetic) | Load forecast (next 15-60 min) |
| **3. Experience-Agent** | `qoe_classification.csv` | Application logs | iperf3 (latency testing) | QoE label (excellent/good/fair/poor) |
| **4. INO-Agent** | `intent_policy_pairs.json` | Telecom ontology | LLM API (Llama/GPT) | Structured policy JSON |
| **5. Coordinator-Agent** | `marl_simulation_data.parquet` | All agents' proposals | Gym environment | Action approval/rejection |
| **6. Executor-Agent** | `action_execution_logs.jsonl` | K8s API | kubectl, Open5GS APIs | Execution status |
| **7. Explainability-Agent** | `explanation_templates.json` | SHAP values | Trained models | Natural language explanation |

---

## 🔄 Data Flow: From Collection to Decision

### Phase 1: Data Collection (Hours 1-2)
```
┌──────────────┐     HTTP GET      ┌──────────────┐
│ 5G Network   │ ◄───────────────► │ Collector    │
│ (Live Infra) │  /metrics/real-time│ Script       │
└──────────────┘                    └──────┬───────┘
                                           │
                                   Every 5 seconds
                                           │
                                    ┌──────▼───────┐
                                    │ CSV Writer   │
                                    │ (Append Row) │
                                    └──────┬───────┘
                                           │
                                  ┌────────▼──────────┐
                                  │ datasets/*.csv    │
                                  │ (Growing File)    │
                                  └───────────────────┘
```

### Phase 2: Anomaly Injection (Hour 2)
```
┌──────────────┐    POST /anomaly/inject    ┌──────────────┐
│ Injection    │ ──────────────────────────►│ FastAPI      │
│ Script       │  {"type":"cpu_spike"}      │ Gateway      │
└──────────────┘                             └──────┬───────┘
                                                    │
                                            Triggers stress-ng
                                                    │
                                            ┌───────▼────────┐
                                            │ System Stress  │
                                            │ (60-120 sec)   │
                                            └───────┬────────┘
                                                    │
                                          CPU/Memory spike
                                                    │
                                            ┌───────▼────────┐
                                            │ Collector sees │
                                            │ high values    │
                                            │ Label: anomaly │
                                            └────────────────┘
```

### Phase 3: Model Training (Hour 4)
```
┌──────────────┐    pd.read_csv()    ┌──────────────┐
│ datasets/    │ ──────────────────►  │ Training     │
│ *.csv        │                      │ Script       │
└──────────────┘                      └──────┬───────┘
                                             │
                                    Train/Test Split
                                             │
                                    ┌────────▼────────┐
                                    │ Sklearn/TF/Torch│
                                    │ model.fit()     │
                                    └────────┬────────┘
                                             │
                                     Model Evaluation
                                             │
                                    ┌────────▼────────┐
                                    │ models/*.pkl    │
                                    │ models/*.h5     │
                                    └─────────────────┘
```

### Phase 4: Real-Time Inference (Production)
```
┌──────────────┐    New Metrics     ┌──────────────┐
│ 5G Network   │ ──────────────────► │ ADR Agent    │
│ (Live)       │  Every 5 seconds    │ (Loaded Model)│
└──────────────┘                     └──────┬───────┘
                                            │
                                   model.predict(X)
                                            │
                              ┌─────────────┴─────────────┐
                              │                           │
                        Normal (0.95)              Anomaly (0.05)
                              │                           │
                        Do Nothing                 ┌──────▼───────┐
                                                  │ Coordinator   │
                                                  │ Agent         │
                                                  └──────┬───────┘
                                                         │
                                                   Approve Action
                                                         │
                                                  ┌──────▼───────┐
                                                  │ Executor     │
                                                  │ Agent        │
                                                  └──────┬───────┘
                                                         │
                                                   Scale UPF
                                                         │
                                                  ┌──────▼───────┐
                                                  │ Explain      │
                                                  │ Agent        │
                                                  └──────┬───────┘
                                                         │
                                              "Scaled UPF because..."
```

---

## 📋 Dataset Checklist (Print This!)

### ✅ Before Starting (Setup)
- [ ] Python 3.9+ installed
- [ ] Virtual environment created
- [ ] `pip install -r requirements.txt` completed
- [ ] 5G network accessible (ping 13.204.169.29)
- [ ] FastAPI endpoint responding (`curl http://13.204.169.29:9998/metrics/real-time`)
- [ ] At least 10GB free disk space
- [ ] (Optional) GPU for faster training

### ✅ Hour 1: Baseline Collection
- [ ] `scripts/collect_adr_data.py` running
- [ ] `scripts/collect_predictive_data.py` running
- [ ] `scripts/collect_qoe_data.py` running
- [ ] Check file sizes growing: `watch -n 10 ls -lh datasets/`
- [ ] Verify no errors in logs

### ✅ Hour 2: Anomaly Injection
- [ ] Injected 5 CPU spikes
- [ ] Injected 3 memory pressure events
- [ ] Injected 3 network delays
- [ ] Injected 2 UE surges
- [ ] Verified anomalies appear in `adr_training_data.csv`

### ✅ Hour 3: Synthetic Generation
- [ ] `predictive_synthetic.csv` created (2,016 rows)
- [ ] `qoe_synthetic.csv` created (700 rows)
- [ ] `intent_policy_pairs.json` created (100 pairs)
- [ ] `marl_simulation_data.parquet` created (20,000 rows)
- [ ] Manually inspected 10 random samples (look realistic?)

### ✅ Hour 4: Model Training
- [ ] ADR model trained (accuracy >90%?)
- [ ] Predictive model trained (MAPE <15%?)
- [ ] Experience model trained (F1 score >85%?)
- [ ] Coordinator model trained (avg reward >5?)
- [ ] All models saved to `models/` directory

### ✅ Final Validation
- [ ] Run `python scripts/validate_datasets.py` (all checks pass)
- [ ] Test inference: `python scripts/test_inference.py` (predictions make sense)
- [ ] Check model sizes: `ls -lh models/` (reasonable sizes?)
- [ ] Commit to version control: `git add datasets/ models/`

---

## 🎯 Expected File Sizes

| File | Rows | Columns | Size | Collection Method |
|------|------|---------|------|-------------------|
| `adr_training_data.csv` | 3,500 | 10 | ~500 KB | Real + Injection |
| `predictive_timeseries.csv` | 2,000 | 9 | ~300 KB | Real + Synthetic |
| `qoe_classification.csv` | 1,000 | 10 | ~200 KB | Real + Synthetic |
| `intent_policy_pairs.json` | 100 | - | ~50 KB | Hand-crafted |
| `marl_simulation_data.parquet` | 20,000 | 30 | ~5 MB | Simulated |
| `adr_model.pkl` | - | - | ~5 MB | Trained model |
| `predictive_model.h5` | - | - | ~10 MB | Trained model |
| `experience_model.pkl` | - | - | ~3 MB | Trained model |
| `coordinator_model.pth` | - | - | ~20 MB | Trained model |
| **TOTAL** | **26,600** | - | **~44 MB** | - |

---

## 🚀 One-Command Quickstart

```bash
# Clone or create project
mkdir AI_Agents_Network && cd AI_Agents_Network

# Setup environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run entire pipeline (4 hours)
python scripts/run_full_pipeline.py

# This will:
# 1. Collect baseline data (1 hour)
# 2. Inject anomalies (1 hour)
# 3. Generate synthetic data (1 hour)
# 4. Train all models (1 hour)
# 5. Validate and save everything
```

---

## 📊 Data Quality Metrics

### ADR Dataset Quality
```python
# Good indicators:
- Normal samples: 70-80%
- Anomaly samples: 20-30%
- CPU range: 0-100% (realistic)
- No missing values: 100%
- Timestamps sequential: Yes
- Anomaly duration: 60-300 seconds each

# Red flags:
- All samples labeled "normal" (injection failed!)
- CPU values >100% (data corruption)
- Timestamps out of order (collection bug)
- Duplicate rows (logging error)
```

### Predictive Dataset Quality
```python
# Good indicators:
- Covers all 24 hours
- Weekend pattern different from weekday
- Peak hours visible (12pm, 6pm)
- No missing timestamps
- UE count range: 0-50 (realistic)

# Red flags:
- Flat line (no variation)
- All same UE count (static data)
- Negative values (impossible)
- Missing hours (gaps in collection)
```

### Experience Dataset Quality
```python
# Good indicators:
- All 4 QoE labels present
- Latency inversely correlated with label (poor = high latency)
- Multiple service types
- Realistic metric ranges

# Red flags:
- 90% one label (imbalanced)
- Latency <0 or >1000ms (outliers)
- All same service type (not diverse)
```

---

## 🎯 Success Metrics (After 4 Hours)

| Metric | Target | How to Verify |
|--------|--------|---------------|
| **Data Collection Complete** | 100% | All 5 datasets exist |
| **Dataset Sizes** | Meet minimums | Row counts match specs |
| **Data Quality** | No errors | `validate_datasets.py` passes |
| **Models Trained** | 5 models | All `.pkl/.h5/.pth` files exist |
| **ADR Accuracy** | >90% | Check training logs |
| **Predictive MAPE** | <15% | Check evaluation metrics |
| **Experience F1** | >85% | Check classification report |
| **Coordinator Reward** | >5 | Check RL training curve |
| **Total Time** | 4 hours | Timestamp logs |

---

## 🎉 You're Ready!

You now have:
1. ✅ Clear understanding of what datasets are needed
2. ✅ Specifications for each dataset (schema, size, labels)
3. ✅ Collection methods (real-time, injection, synthetic)
4. ✅ Quality criteria (how to validate good data)
5. ✅ Timeline and checklist (4-hour plan)

**Next Step**: Let's create the actual data collection scripts! 🚀

Would you like me to generate:
- [ ] Data collection scripts (`collect_adr_data.py`, etc.)
- [ ] Synthetic data generators
- [ ] Model training scripts
- [ ] Validation scripts
- [ ] Full pipeline orchestrator

**Reply with what you want to build next!**



