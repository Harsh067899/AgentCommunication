"""
ADR-Agent Data Collector
Collects baseline and anomaly data for Anomaly Detection & Remediation Agent
"""

import sys
import os
import time
import pandas as pd
import argparse
from datetime import datetime

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.utils import (
    NetworkMonitor, MetricsCalculator, Logger, ProgressBar,
    ping_latency, measure_packet_loss, format_timestamp
)

class ADRDataCollector:
    """Collect data for ADR-Agent training"""
    
    def __init__(self, output_file="datasets/adr_training_data.csv"):
        self.output_file = output_file
        self.monitor = NetworkMonitor()
        self.calculator = MetricsCalculator()
        self.data = []
        
    def collect_sample(self, label="normal"):
        """Collect a single data sample"""
        # Get real-time metrics
        metrics = self.monitor.get_real_time_metrics()
        
        if metrics is None:
            Logger.warning("Failed to collect metrics, using defaults")
            metrics = {
                'cpu_usage': 5.0,
                'memory_usage': 60.0,
                'active_ues': 2,
                'active_sessions': 3,
                'total_registrations': 6
            }
        
        # Calculate derived metrics
        registration_rate = self.calculator.calculate_registration_rate(
            metrics.get('total_registrations', 6)
        )
        
        # Measure network metrics
        latency = ping_latency()
        packet_loss = measure_packet_loss()
        
        # Build data sample
        sample = {
            'timestamp': format_timestamp(),
            'cpu_usage': metrics.get('cpu_usage', 5.0),
            'memory_usage': metrics.get('memory_usage', 60.0),
            'active_ues': metrics.get('active_ues', 2),
            'active_sessions': metrics.get('active_sessions', 3),
            'registration_rate': registration_rate,
            'session_success_rate': 100.0,  # Calculate from actual data if available
            'error_count': 0,  # Parse from logs if available
            'network_latency_ms': latency,
            'packet_loss_percent': packet_loss,
            'label': label
        }
        
        self.data.append(sample)
        return sample
    
    def collect_baseline(self, duration_hours=4, interval_seconds=5):
        """Collect baseline (normal) data"""
        Logger.header(f"🔍 Collecting Baseline Data for {duration_hours} hours")
        
        total_samples = int((duration_hours * 3600) / interval_seconds)
        progress = ProgressBar(total_samples, "Baseline Collection")
        
        Logger.info(f"Target: {total_samples} samples at {interval_seconds}s intervals")
        Logger.info(f"Output: {self.output_file}")
        
        start_time = time.time()
        end_time = start_time + (duration_hours * 3600)
        
        sample_count = 0
        
        while time.time() < end_time:
            try:
                sample = self.collect_sample(label='normal')
                sample_count += 1
                progress.update()
                
                # Print status every 60 samples (5 minutes)
                if sample_count % 60 == 0:
                    Logger.info(f"Collected {sample_count}/{total_samples} samples")
                    Logger.info(f"Last CPU: {sample['cpu_usage']:.1f}%, Memory: {sample['memory_usage']:.1f}%, UEs: {sample['active_ues']}")
                
                # Save checkpoint every 360 samples (30 minutes)
                if sample_count % 360 == 0:
                    self.save_data()
                    Logger.success(f"Checkpoint saved: {sample_count} samples")
                
                time.sleep(interval_seconds)
                
            except KeyboardInterrupt:
                Logger.warning("\n⚠️  Collection interrupted by user")
                break
            except Exception as e:
                Logger.error(f"Error collecting sample: {e}")
                time.sleep(interval_seconds)
        
        self.save_data()
        Logger.success(f"✅ Baseline collection complete: {sample_count} samples")
        
        return sample_count
    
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
        Logger.success(f"💾 Saved {len(df)} samples to {self.output_file}")
        
        # Print summary
        self.print_summary(df)
    
    def print_summary(self, df):
        """Print data summary"""
        Logger.section("📊 Data Summary")
        print(f"Total samples: {len(df)}")
        print(f"\nLabel distribution:")
        print(df['label'].value_counts())
        print(f"\nMetric ranges:")
        print(f"  CPU: {df['cpu_usage'].min():.1f}% - {df['cpu_usage'].max():.1f}%")
        print(f"  Memory: {df['memory_usage'].min():.1f}% - {df['memory_usage'].max():.1f}%")
        print(f"  Active UEs: {df['active_ues'].min()} - {df['active_ues'].max()}")
        print(f"  Latency: {df['network_latency_ms'].min():.1f}ms - {df['network_latency_ms'].max():.1f}ms")
        print()

def main():
    parser = argparse.ArgumentParser(description='Collect ADR-Agent training data')
    parser.add_argument('--duration', type=float, default=4.0,
                        help='Collection duration in hours (default: 4)')
    parser.add_argument('--interval', type=int, default=5,
                        help='Collection interval in seconds (default: 5)')
    parser.add_argument('--output', type=str, default='datasets/adr_training_data.csv',
                        help='Output CSV file')
    parser.add_argument('--mode', type=str, default='baseline',
                        choices=['baseline', 'test'],
                        help='Collection mode')
    
    args = parser.parse_args()
    
    # Test mode (short duration for testing)
    if args.mode == 'test':
        Logger.warning("🧪 TEST MODE - Short 2-minute collection")
        args.duration = 2/60  # 2 minutes
    
    collector = ADRDataCollector(output_file=args.output)
    
    try:
        collector.collect_baseline(
            duration_hours=args.duration,
            interval_seconds=args.interval
        )
    except KeyboardInterrupt:
        Logger.warning("\n⚠️  Collection stopped by user")
        collector.save_data()

if __name__ == "__main__":
    main()



