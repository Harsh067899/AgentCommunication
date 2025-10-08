"""
Generate Synthetic Time-Series Data for Predictive-Agent
Creates realistic UE connection patterns with daily/weekly seasonality
"""

import sys
import os
import numpy as np
import pandas as pd
import argparse
from datetime import datetime, timedelta

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.utils import Logger, DataValidator

def generate_realistic_ue_pattern(days=7, start_date='2025-10-01'):
    """Generate synthetic UE connection pattern with seasonality"""
    
    Logger.header(f"📊 Generating {days} days of synthetic time-series data")
    
    # Create timestamps (5-minute intervals)
    samples_per_day = 288  # 24 hours * 12 (5-min intervals)
    total_samples = days * samples_per_day
    
    start = pd.to_datetime(start_date)
    timestamps = pd.date_range(start=start, periods=total_samples, freq='5T')
    
    Logger.info(f"Total samples: {total_samples}")
    Logger.info(f"Date range: {timestamps[0]} to {timestamps[-1]}")
    
    # Base load (random walk around 2-3 UEs)
    np.random.seed(42)
    base_load = np.random.poisson(lam=2.0, size=total_samples)
    
    # Daily pattern (peak during business hours 9am-6pm)
    hours = timestamps.hour.values
    daily_pattern = np.where(
        (hours >= 9) & (hours <= 18),
        np.random.poisson(lam=5, size=total_samples),
        np.zeros(total_samples)
    )
    
    # Peak hours (lunch 12pm, evening 6pm)
    peak_pattern = np.where(
        (hours == 12) | (hours == 18),
        np.random.poisson(lam=4, size=total_samples),
        np.zeros(total_samples)
    )
    
    # Weekend reduction (-50% traffic)
    is_weekend = timestamps.dayofweek.isin([5, 6]).astype(int)
    is_weekend_vals = is_weekend.values if hasattr(is_weekend, 'values') else is_weekend
    weekend_factor = 1 - (is_weekend_vals * 0.5)
    
    # Special events (random spikes on 2 days)
    event_days = np.random.choice(days, size=2, replace=False)
    event_pattern = np.zeros(total_samples)
    for event_day in event_days:
        event_start = event_day * samples_per_day + 120  # 10am
        event_end = event_start + 48  # 4 hours
        event_pattern[event_start:event_end] = np.random.poisson(lam=10, size=event_end-event_start)
    
    # Combine all patterns
    active_ues = (base_load + daily_pattern + peak_pattern + event_pattern) * weekend_factor
    active_ues = np.clip(active_ues, 0, 50).astype(int)
    
    # Calculate derived metrics
    registration_rate = np.gradient(active_ues) * 12  # per hour (5min intervals)
    registration_rate = np.clip(registration_rate, 0, 20)  # Max 20/hour
    
    session_rate = active_ues * 0.3 + np.random.normal(0, 0.5, total_samples)
    session_rate = np.clip(session_rate, 0, 30)
    
    # Time features
    hour_of_day = timestamps.hour.values if hasattr(timestamps.hour, 'values') else timestamps.hour
    day_of_week = timestamps.dayofweek.values if hasattr(timestamps.dayofweek, 'values') else timestamps.dayofweek
    is_weekend_flag = is_weekend_vals
    
    # External events
    is_holiday = np.zeros(total_samples, dtype=int)
    external_event = ['none'] * total_samples
    
    # Mark special events
    for event_day in event_days:
        event_start = event_day * samples_per_day
        event_end = event_start + samples_per_day
        for i in range(event_start, min(event_end, total_samples)):
            external_event[i] = 'special_event'
    
    # Create DataFrame
    df = pd.DataFrame({
        'timestamp': timestamps,
        'active_ues': active_ues,
        'registration_rate': registration_rate,
        'session_rate': session_rate,
        'hour_of_day': hour_of_day,
        'day_of_week': day_of_week,
        'is_weekend': is_weekend_flag,
        'is_holiday': is_holiday,
        'external_event': external_event
    })
    
    Logger.success(f"✅ Generated {len(df)} samples")
    
    # Print summary
    Logger.section("📊 Data Summary")
    print(f"Active UEs range: {df['active_ues'].min()} - {df['active_ues'].max()}")
    print(f"Average UEs: {df['active_ues'].mean():.1f}")
    print(f"Weekday average: {df[df['is_weekend']==0]['active_ues'].mean():.1f}")
    print(f"Weekend average: {df[df['is_weekend']==1]['active_ues'].mean():.1f}")
    print(f"Peak hour (12pm): {df[df['hour_of_day']==12]['active_ues'].mean():.1f}")
    print(f"Night hour (2am): {df[df['hour_of_day']==2]['active_ues'].mean():.1f}")
    
    return df

def main():
    parser = argparse.ArgumentParser(description='Generate synthetic time-series data')
    parser.add_argument('--days', type=int, default=7,
                        help='Number of days to generate (default: 7)')
    parser.add_argument('--start-date', type=str, default='2025-10-01',
                        help='Start date (default: 2025-10-01)')
    parser.add_argument('--output', type=str, default='datasets/predictive_synthetic.csv',
                        help='Output CSV file')
    
    args = parser.parse_args()
    
    # Generate data
    df = generate_realistic_ue_pattern(
        days=args.days,
        start_date=args.start_date
    )
    
    # Save to file
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    df.to_csv(args.output, index=False)
    Logger.success(f"💾 Saved to {args.output}")
    
    # Validate
    DataValidator.validate_csv(args.output, expected_rows=args.days*288, expected_cols=9)

if __name__ == "__main__":
    main()

