"""
Anomaly Injection Script
Injects synthetic anomalies into 5G network and collects labeled data
"""

import sys
import os
import time
import pandas as pd
import argparse

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.utils import (
    NetworkMonitor, MetricsCalculator, Logger, ProgressBar,
    ping_latency, measure_packet_loss, format_timestamp
)

# Anomaly scenarios
ANOMALY_SCENARIOS = {
    "cpu_spike": {
        "description": "CPU usage >80% for 60-120 seconds",
        "duration": 120,
        "intensity": 0.9,
        "label": "cpu_anomaly"
    },
    "memory_pressure": {
        "description": "Memory usage >85% for 120-180 seconds",
        "duration": 180,
        "intensity": 0.9,
        "label": "memory_anomaly"
    },
    "network_delay": {
        "description": "Network latency >100ms, packet loss >2%",
        "duration": 90,
        "intensity": 0.7,
        "label": "network_anomaly"
    },
    "ue_surge": {
        "description": "Rapid UE connection surge",
        "duration": 60,
        "intensity": 0.8,
        "label": "ue_surge_anomaly"
    },
    "session_failure": {
        "description": "PDU session failures",
        "duration": 120,
        "intensity": 0.6,
        "label": "session_failure_anomaly"
    }
}

class AnomalyInjector:
    """Inject anomalies and collect data"""
    
    def __init__(self, output_file="datasets/adr_anomalies.csv"):
        self.output_file = output_file
        self.monitor = NetworkMonitor()
        self.calculator = MetricsCalculator()
        self.data = []
    
    def inject_single_anomaly(self, anomaly_type, collect_duration=None):
        """Inject a single anomaly and collect data"""
        
        if anomaly_type not in ANOMALY_SCENARIOS:
            Logger.error(f"Unknown anomaly type: {anomaly_type}")
            return 0
        
        scenario = ANOMALY_SCENARIOS[anomaly_type]
        duration = collect_duration or scenario['duration']
        intensity = scenario['intensity']
        label = scenario['label']
        
        Logger.agent("ADR", f"Injecting {anomaly_type}...")
        Logger.info(f"Description: {scenario['description']}")
        Logger.info(f"Duration: {duration}s, Intensity: {intensity}")
        
        # Inject anomaly
        success = self.monitor.inject_anomaly(
            anomaly_type=anomaly_type,
            duration_seconds=duration,
            intensity=intensity
        )
        
        if not success:
            Logger.warning(f"Injection may have failed, continuing to collect data...")
        
        # Collect data during anomaly
        samples_collected = 0
        interval = 5  # 5 seconds
        num_samples = int(duration / interval)
        
        progress = ProgressBar(num_samples, f"Collecting {anomaly_type}")
        
        for i in range(num_samples):
            try:
                # Get metrics
                metrics = self.monitor.get_real_time_metrics()
                
                if metrics is None:
                    # Use simulated anomaly values if API unavailable
                    metrics = self._simulate_anomaly_metrics(anomaly_type, i, num_samples)
                
                # Calculate derived metrics
                registration_rate = self.calculator.calculate_registration_rate(
                    metrics.get('total_registrations', 6)
                )
                
                # Measure network
                latency = ping_latency()
                packet_loss = measure_packet_loss()
                
                # Build sample
                sample = {
                    'timestamp': format_timestamp(),
                    'cpu_usage': metrics.get('cpu_usage', 5.0),
                    'memory_usage': metrics.get('memory_usage', 60.0),
                    'active_ues': metrics.get('active_ues', 2),
                    'active_sessions': metrics.get('active_sessions', 3),
                    'registration_rate': registration_rate,
                    'session_success_rate': 100.0 if anomaly_type != 'session_failure' else 70.0,
                    'error_count': 0 if anomaly_type != 'session_failure' else 10,
                    'network_latency_ms': latency,
                    'packet_loss_percent': packet_loss,
                    'label': label
                }
                
                self.data.append(sample)
                samples_collected += 1
                progress.update()
                
                time.sleep(interval)
                
            except KeyboardInterrupt:
                Logger.warning("Collection interrupted")
                break
            except Exception as e:
                Logger.error(f"Error: {e}")
                time.sleep(interval)
        
        Logger.success(f"✅ Collected {samples_collected} samples for {anomaly_type}")
        return samples_collected
    
    def _simulate_anomaly_metrics(self, anomaly_type, step, total_steps):
        """Simulate anomaly metrics when API is unavailable"""
        import random
        
        # Base metrics
        base_cpu = 50.0
        base_memory = 65.0
        base_ues = 3
        
        # Anomaly-specific adjustments
        if anomaly_type == "cpu_spike":
            cpu = base_cpu + (step / total_steps) * 45  # Ramp up to 95%
            memory = base_memory + random.uniform(-5, 5)
        elif anomaly_type == "memory_pressure":
            cpu = base_cpu + random.uniform(-5, 10)
            memory = base_memory + (step / total_steps) * 30  # Ramp up to 95%
        elif anomaly_type == "ue_surge":
            cpu = base_cpu + random.uniform(10, 30)
            memory = base_memory + random.uniform(5, 15)
            base_ues = 3 + int((step / total_steps) * 20)  # Surge to 23 UEs
        else:
            cpu = base_cpu + random.uniform(10, 20)
            memory = base_memory + random.uniform(5, 10)
        
        return {
            'cpu_usage': min(98.0, cpu),
            'memory_usage': min(95.0, memory),
            'active_ues': base_ues,
            'active_sessions': base_ues + 1,
            'total_registrations': base_ues * 2
        }
    
    def inject_automated_sequence(self):
        """Inject a sequence of anomalies automatically"""
        Logger.header("🔥 Automated Anomaly Injection Sequence")
        
        injection_plan = [
            ("cpu_spike", 120, 2),      # 2 CPU spikes
            ("memory_pressure", 180, 2), # 2 memory pressures
            ("network_delay", 90, 2),    # 2 network delays
            ("ue_surge", 60, 1),         # 1 UE surge
            ("session_failure", 120, 1), # 1 session failure
        ]
        
        total_injections = sum(count for _, _, count in injection_plan)
        Logger.info(f"Total injections planned: {total_injections}")
        
        completed = 0
        
        for anomaly_type, duration, count in injection_plan:
            for i in range(count):
                Logger.section(f"Injection {completed+1}/{total_injections}: {anomaly_type} #{i+1}")
                
                self.inject_single_anomaly(anomaly_type, duration)
                completed += 1
                
                # Wait between injections
                if completed < total_injections:
                    Logger.info(f"⏳ Waiting 60 seconds before next injection...")
                    time.sleep(60)
        
        self.save_data()
        Logger.success(f"✅ Automated injection complete: {completed} anomalies injected")
    
    def save_data(self):
        """Save collected data to CSV"""
        if not self.data:
            Logger.warning("No data to save")
            return
        
        df = pd.DataFrame(self.data)
        
        # Create directory if needed
        os.makedirs(os.path.dirname(self.output_file), exist_ok=True)
        
        # Save to CSV
        df.to_csv(self.output_file, index=False)
        Logger.success(f"💾 Saved {len(df)} anomaly samples to {self.output_file}")
        
        # Print summary
        self.print_summary(df)
    
    def print_summary(self, df):
        """Print data summary"""
        Logger.section("📊 Anomaly Data Summary")
        print(f"Total samples: {len(df)}")
        print(f"\nLabel distribution:")
        print(df['label'].value_counts())
        print(f"\nAnomaly metric ranges:")
        print(f"  CPU: {df['cpu_usage'].min():.1f}% - {df['cpu_usage'].max():.1f}%")
        print(f"  Memory: {df['memory_usage'].min():.1f}% - {df['memory_usage'].max():.1f}%")
        print(f"  Latency: {df['network_latency_ms'].min():.1f}ms - {df['network_latency_ms'].max():.1f}ms")
        print()

def main():
    parser = argparse.ArgumentParser(description='Inject anomalies and collect data')
    parser.add_argument('--anomaly', type=str, default='automated',
                        choices=['automated', 'cpu_spike', 'memory_pressure', 
                                'network_delay', 'ue_surge', 'session_failure'],
                        help='Anomaly type to inject')
    parser.add_argument('--duration', type=int, default=None,
                        help='Override duration in seconds')
    parser.add_argument('--output', type=str, default='datasets/adr_anomalies.csv',
                        help='Output CSV file')
    
    args = parser.parse_args()
    
    injector = AnomalyInjector(output_file=args.output)
    
    try:
        if args.anomaly == 'automated':
            injector.inject_automated_sequence()
        else:
            injector.inject_single_anomaly(args.anomaly, args.duration)
            injector.save_data()
    except KeyboardInterrupt:
        Logger.warning("\n⚠️  Injection stopped by user")
        injector.save_data()

if __name__ == "__main__":
    main()



