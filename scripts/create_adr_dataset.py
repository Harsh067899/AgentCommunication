"""Create combined ADR dataset with normal + synthetic anomalies"""
import pandas as pd
import numpy as np

# Create synthetic ADR dataset
normal_samples = []
for i in range(700):
    normal_samples.append({
        'timestamp': f'2025-10-{i%30+1:02d}T{i%24:02d}:00:00Z',
        'cpu_usage': np.random.uniform(5, 70),
        'memory_usage': np.random.uniform(50, 75),
        'active_ues': np.random.randint(0, 10),
        'active_sessions': np.random.randint(0, 15),
        'registration_rate': np.random.uniform(0, 5),
        'session_success_rate': np.random.uniform(95, 100),
        'error_count': np.random.randint(0, 3),
        'network_latency_ms': np.random.uniform(10, 30),
        'packet_loss_percent': np.random.uniform(0, 0.5),
        'label': 'normal'
    })

# Anomaly samples
anomaly_samples = []
for _ in range(100):
    anomaly_samples.append({
        'timestamp': f'2025-10-{np.random.randint(1,31):02d}T{np.random.randint(0,24):02d}:00:00Z',
        'cpu_usage': np.random.uniform(80, 98),
        'memory_usage': np.random.uniform(50, 70),
        'active_ues': np.random.randint(0, 10),
        'active_sessions': np.random.randint(0, 15),
        'registration_rate': np.random.uniform(0, 5),
        'session_success_rate': np.random.uniform(95, 100),
        'error_count': np.random.randint(0, 3),
        'network_latency_ms': np.random.uniform(10, 30),
        'packet_loss_percent': np.random.uniform(0, 0.5),
        'label': 'cpu_anomaly'
    })

for _ in range(100):
    anomaly_samples.append({
        'timestamp': f'2025-10-{np.random.randint(1,31):02d}T{np.random.randint(0,24):02d}:00:00Z',
        'cpu_usage': np.random.uniform(5, 70),
        'memory_usage': np.random.uniform(85, 98),
        'active_ues': np.random.randint(0, 10),
        'active_sessions': np.random.randint(0, 15),
        'registration_rate': np.random.uniform(0, 5),
        'session_success_rate': np.random.uniform(95, 100),
        'error_count': np.random.randint(0, 3),
        'network_latency_ms': np.random.uniform(10, 30),
        'packet_loss_percent': np.random.uniform(0, 0.5),
        'label': 'memory_anomaly'
    })

for _ in range(100):
    anomaly_samples.append({
        'timestamp': f'2025-10-{np.random.randint(1,31):02d}T{np.random.randint(0,24):02d}:00:00Z',
        'cpu_usage': np.random.uniform(5, 70),
        'memory_usage': np.random.uniform(50, 75),
        'active_ues': np.random.randint(0, 10),
        'active_sessions': np.random.randint(0, 15),
        'registration_rate': np.random.uniform(0, 5),
        'session_success_rate': np.random.uniform(95, 100),
        'error_count': np.random.randint(0, 3),
        'network_latency_ms': np.random.uniform(100, 250),
        'packet_loss_percent': np.random.uniform(2, 10),
        'label': 'network_anomaly'
    })

# Combine
df = pd.DataFrame(normal_samples + anomaly_samples)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Save
df.to_csv('datasets/adr_training_data.csv', index=False)
print(f"✅ Created datasets/adr_training_data.csv: {len(df)} samples")
print(f"   Normal: {(df['label']=='normal').sum()}")
print(f"   Anomalies: {(df['label']!='normal').sum()}")



