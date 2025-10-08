"""
Generate Synthetic QoE (Quality of Experience) Data
Creates realistic QoE samples with varying network conditions
"""

import sys
import os
import numpy as np
import pandas as pd
import argparse

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.utils import Logger, DataValidator, format_timestamp

def generate_qoe_sample(label):
    """Generate a single QoE sample for given label"""
    
    # Service types
    service_types = ['video_streaming', 'web_browsing', 'gaming', 'video_call']
    service_type = np.random.choice(service_types)
    
    # Generate metrics based on label
    if label == 'excellent':
        latency = np.random.uniform(5, 20)
        jitter = np.random.uniform(1, 5)
        packet_loss = np.random.uniform(0, 0.5)
        throughput = np.random.uniform(20, 50)
        signal_strength = np.random.uniform(-90, -70)
    elif label == 'good':
        latency = np.random.uniform(20, 50)
        jitter = np.random.uniform(5, 10)
        packet_loss = np.random.uniform(0.5, 1.0)
        throughput = np.random.uniform(10, 20)
        signal_strength = np.random.uniform(-100, -90)
    elif label == 'fair':
        latency = np.random.uniform(50, 100)
        jitter = np.random.uniform(10, 20)
        packet_loss = np.random.uniform(1.0, 3.0)
        throughput = np.random.uniform(5, 10)
        signal_strength = np.random.uniform(-110, -100)
    else:  # poor
        latency = np.random.uniform(100, 250)
        jitter = np.random.uniform(20, 50)
        packet_loss = np.random.uniform(3.0, 10.0)
        throughput = np.random.uniform(1, 5)
        signal_strength = np.random.uniform(-120, -110)
    
    # Handover count (mobility)
    handover_count = np.random.randint(0, 3) if label in ['fair', 'poor'] else 0
    
    return {
        'timestamp': format_timestamp(),
        'ue_id': f'imsi-00101000000000{np.random.randint(1, 10)}',
        'service_type': service_type,
        'latency_ms': round(latency, 2),
        'jitter_ms': round(jitter, 2),
        'packet_loss_percent': round(packet_loss, 2),
        'throughput_mbps': round(throughput, 2),
        'handover_count': handover_count,
        'signal_strength_dbm': round(signal_strength, 1),
        'qoe_label': label
    }

def generate_qoe_dataset(total_samples=1000, distribution=None):
    """Generate complete QoE dataset"""
    
    Logger.header(f"📊 Generating {total_samples} QoE samples")
    
    # Default distribution
    if distribution is None:
        distribution = {
            'excellent': 0.40,  # 40%
            'good': 0.35,       # 35%
            'fair': 0.15,       # 15%
            'poor': 0.10        # 10%
        }
    
    # Calculate samples per label
    samples_per_label = {
        label: int(total_samples * ratio)
        for label, ratio in distribution.items()
    }
    
    Logger.info(f"Label distribution:")
    for label, count in samples_per_label.items():
        print(f"  {label}: {count} samples ({distribution[label]*100:.0f}%)")
    
    # Generate samples
    data = []
    for label, count in samples_per_label.items():
        Logger.info(f"Generating {count} {label} samples...")
        for _ in range(count):
            data.append(generate_qoe_sample(label))
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Shuffle rows
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    Logger.success(f"✅ Generated {len(df)} QoE samples")
    
    # Print summary
    Logger.section("📊 Data Summary")
    print(f"Total samples: {len(df)}")
    print(f"\nLabel distribution:")
    print(df['qoe_label'].value_counts().sort_index())
    print(f"\nService type distribution:")
    print(df['service_type'].value_counts())
    print(f"\nMetric ranges:")
    print(f"  Latency: {df['latency_ms'].min():.1f}ms - {df['latency_ms'].max():.1f}ms")
    print(f"  Throughput: {df['throughput_mbps'].min():.1f}Mbps - {df['throughput_mbps'].max():.1f}Mbps")
    print(f"  Packet Loss: {df['packet_loss_percent'].min():.2f}% - {df['packet_loss_percent'].max():.2f}%")
    
    return df

def main():
    parser = argparse.ArgumentParser(description='Generate synthetic QoE data')
    parser.add_argument('--samples', type=int, default=1000,
                        help='Number of samples to generate (default: 1000)')
    parser.add_argument('--distribution', type=str, default=None,
                        help='Label distribution (e.g., "excellent:0.4,good:0.35,fair:0.15,poor:0.1")')
    parser.add_argument('--output', type=str, default='datasets/qoe_synthetic.csv',
                        help='Output CSV file')
    
    args = parser.parse_args()
    
    # Parse distribution if provided
    distribution = None
    if args.distribution:
        try:
            distribution = {}
            for pair in args.distribution.split(','):
                label, ratio = pair.split(':')
                distribution[label.strip()] = float(ratio)
        except:
            Logger.error("Invalid distribution format")
            return
    
    # Generate data
    df = generate_qoe_dataset(
        total_samples=args.samples,
        distribution=distribution
    )
    
    # Save to file
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    df.to_csv(args.output, index=False)
    Logger.success(f"💾 Saved to {args.output}")
    
    # Validate
    DataValidator.validate_csv(args.output, expected_rows=args.samples, expected_cols=10)

if __name__ == "__main__":
    main()



