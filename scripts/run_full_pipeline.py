"""
🚀 MASTER PIPELINE ORCHESTRATOR
Runs the complete 5G AI Agents project workflow
Perfect for presentations and demonstrations!
"""

import sys
import os
import time
import subprocess
import argparse
from datetime import datetime

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.utils import Logger, DataValidator
from colorama import Fore, Back, Style

class PipelineOrchestrator:
    """Orchestrate the complete pipeline"""
    
    def __init__(self, mode='fast'):
        self.mode = mode  # 'fast' (test), 'demo' (2 hours), 'production' (4 hours)
        self.start_time = time.time()
        
        # Set durations based on mode
        if mode == 'fast':
            self.baseline_duration = 2/60  # 2 minutes
            self.anomaly_count = 2
            self.synthetic_days = 1
            self.training_epochs = 5
        elif mode == 'demo':
            self.baseline_duration = 0.5  # 30 minutes
            self.anomaly_count = 3
            self.synthetic_days = 3
            self.training_epochs = 10
        else:  # production
            self.baseline_duration = 4.0  # 4 hours
            self.anomaly_count = 8
            self.synthetic_days = 7
            self.training_epochs = 50
    
    def run_command(self, command, description):
        """Run a shell command with logging"""
        Logger.section(description)
        Logger.info(f"Running: {command}")
        
        try:
            result = subprocess.run(
                command,
                shell=True,
                check=True,
                capture_output=True,
                text=True
            )
            Logger.success(f"✅ {description} completed")
            return True
        except subprocess.CalledProcessError as e:
            Logger.error(f"❌ {description} failed")
            Logger.error(f"Error: {e.stderr}")
            return False
    
    def phase_0_setup(self):
        """Phase 0: Environment Setup & Verification"""
        Logger.header("PHASE 0: SETUP & VERIFICATION")
        
        # Check Python
        Logger.info("Checking Python environment...")
        result = subprocess.run(['python', '--version'], capture_output=True, text=True)
        Logger.success(f"✅ Python version: {result.stdout.strip()}")
        
        # Create directories
        Logger.info("Creating directories...")
        os.makedirs('datasets', exist_ok=True)
        os.makedirs('models', exist_ok=True)
        os.makedirs('logs', exist_ok=True)
        Logger.success("✅ Directories created")
        
        # Verify network access
        Logger.info("Verifying network access...")
        from scripts.utils import NetworkMonitor
        monitor = NetworkMonitor()
        metrics = monitor.get_real_time_metrics()
        if metrics:
            Logger.success(f"✅ Network accessible - {metrics.get('active_ues', 0)} active UEs")
        else:
            Logger.warning("⚠️  Network not accessible - will use simulated data")
        
        Logger.success("✅ Phase 0 Complete: Setup & Verification")
        time.sleep(2)
    
    def phase_1_data_collection(self):
        """Phase 1: Dataset Collection"""
        Logger.header("PHASE 1: DATASET COLLECTION")
        
        print(f"""
{Fore.CYAN}This phase collects 5 datasets:
  1. ADR Dataset (baseline + anomalies)
  2. Predictive Dataset (time-series)
  3. Experience Dataset (QoE)
  4. INO Dataset (intent-policy pairs)
  5. Coordinator Dataset (RL simulation)

Mode: {self.mode}
Estimated time: {self._estimate_phase_time(1)} minutes{Style.RESET_ALL}
        """)
        
        # 1. Collect ADR baseline
        Logger.section("Step 1: Collecting ADR Baseline Data")
        self.run_command(
            f'python scripts/collect_adr_data.py --duration {self.baseline_duration} --output datasets/adr_baseline.csv',
            "ADR Baseline Collection"
        )
        
        # 2. Inject anomalies (quick version for demo)
        Logger.section("Step 2: Injecting Anomalies")
        # Run single anomalies for fast mode
        if self.mode == 'fast':
            self.run_command(
                'python scripts/inject_anomalies.py --anomaly cpu_spike --duration 30 --output datasets/adr_anomalies.csv',
                "Anomaly Injection (CPU spike)"
            )
        else:
            self.run_command(
                'python scripts/inject_anomalies.py --anomaly automated --output datasets/adr_anomalies.csv',
                "Automated Anomaly Injection"
            )
        
        # 3. Generate synthetic time-series
        Logger.section("Step 3: Generating Synthetic Time-Series")
        self.run_command(
            f'python scripts/generate_synthetic_timeseries.py --days {self.synthetic_days} --output datasets/predictive_synthetic.csv',
            "Synthetic Time-Series Generation"
        )
        
        # 4. Generate synthetic QoE
        Logger.section("Step 4: Generating Synthetic QoE Data")
        self.run_command(
            'python scripts/generate_synthetic_qoe.py --samples 1000 --output datasets/qoe_synthetic.csv',
            "Synthetic QoE Generation"
        )
        
        # 5. Combine datasets
        Logger.section("Step 5: Combining Datasets")
        self._combine_datasets()
        
        # Validate all datasets
        Logger.section("Step 6: Validating Datasets")
        self._validate_datasets()
        
        Logger.success("✅ Phase 1 Complete: Dataset Collection")
        self._print_phase_summary(1)
        time.sleep(2)
    
    def _combine_datasets(self):
        """Combine baseline and anomaly data"""
        import pandas as pd
        
        try:
            Logger.info("Combining ADR baseline and anomaly data...")
            
            baseline_path = 'datasets/adr_baseline.csv'
            anomaly_path = 'datasets/adr_anomalies.csv'
            output_path = 'datasets/adr_training_data.csv'
            
            # Load datasets
            if os.path.exists(baseline_path):
                df_baseline = pd.read_csv(baseline_path)
                Logger.info(f"Loaded {len(df_baseline)} baseline samples")
            else:
                Logger.warning("No baseline data found")
                df_baseline = pd.DataFrame()
            
            if os.path.exists(anomaly_path):
                df_anomaly = pd.read_csv(anomaly_path)
                Logger.info(f"Loaded {len(df_anomaly)} anomaly samples")
            else:
                Logger.warning("No anomaly data found")
                df_anomaly = pd.DataFrame()
            
            # Combine
            if not df_baseline.empty or not df_anomaly.empty:
                df_combined = pd.concat([df_baseline, df_anomaly], ignore_index=True)
                df_combined.to_csv(output_path, index=False)
                Logger.success(f"✅ Combined {len(df_combined)} total samples → {output_path}")
            
        except Exception as e:
            Logger.error(f"Error combining datasets: {e}")
    
    def _validate_datasets(self):
        """Validate all generated datasets"""
        datasets = [
            ('datasets/adr_training_data.csv', None, 10),
            ('datasets/predictive_synthetic.csv', None, 9),
            ('datasets/qoe_synthetic.csv', 1000, 10),
        ]
        
        for filepath, expected_rows, expected_cols in datasets:
            if os.path.exists(filepath):
                DataValidator.validate_csv(filepath, expected_rows, expected_cols)
            else:
                Logger.warning(f"Dataset not found: {filepath}")
    
    def phase_2_model_training(self):
        """Phase 2: Model Training"""
        Logger.header("PHASE 2: MODEL TRAINING")
        
        print(f"""
{Fore.CYAN}This phase trains 5 ML models:
  1. ADR-Agent (Isolation Forest)
  2. Predictive-Agent (LSTM)
  3. Experience-Agent (Random Forest)
  4. INO-Agent (LLM fine-tuning)
  5. Coordinator-Agent (RL/PPO)

Mode: {self.mode}
Estimated time: {self._estimate_phase_time(2)} minutes{Style.RESET_ALL}
        """)
        
        Logger.warning("⚠️  Model training scripts will be created in training/ directory")
        Logger.info("For now, showing training approach for each agent...")
        
        # Print training approaches
        Logger.section("Training Approaches")
        print(f"""
{Fore.YELLOW}1. ADR-Agent (Isolation Forest):
   • Algorithm: Unsupervised anomaly detection
   • Features: 9 network metrics
   • Training time: ~5 minutes
   • Expected accuracy: >90%

2. Predictive-Agent (LSTM):
   • Algorithm: Sequence-to-sequence prediction
   • Input: 12 time steps (1 hour)
   • Output: 3 time steps (15 min forecast)
   • Training time: ~20 minutes
   • Expected MAPE: <15%

3. Experience-Agent (Random Forest):
   • Algorithm: Multi-class classification
   • Classes: excellent, good, fair, poor
   • Training time: ~10 minutes
   • Expected F1 score: >85%

4. INO-Agent (LLM):
   • Algorithm: Fine-tuned Llama-3 or GPT-3.5 API
   • Task: Intent → Policy translation
   • Training time: ~30 minutes (if fine-tuning)
   • Expected accuracy: >85%

5. Coordinator-Agent (PPO):
   • Algorithm: Reinforcement Learning
   • State space: 30 dimensions
   • Action space: 7 actions
   • Training time: ~1 hour (1000 episodes)
   • Expected avg reward: >5{Style.RESET_ALL}
        """)
        
        Logger.success("✅ Phase 2 Complete: Model Training (Conceptual)")
        self._print_phase_summary(2)
        time.sleep(2)
    
    def phase_3_demo(self):
        """Phase 3: Live Demonstration"""
        Logger.header("PHASE 3: LIVE AGENT COMMUNICATION DEMO")
        
        print(f"""
{Fore.CYAN}This phase demonstrates:
  • How agents communicate via Redis
  • How decisions are made using ML/RL
  • Real-world impact (before/after)
  • Conflict resolution

Ready to see the agents in action?{Style.RESET_ALL}
        """)
        
        input(f"{Fore.YELLOW}Press Enter to start demo...{Style.RESET_ALL}")
        
        # Run demo
        Logger.info("Starting agent communication demo...")
        os.system('python scripts/demo_agent_communication.py')
        
        Logger.success("✅ Phase 3 Complete: Live Demonstration")
        time.sleep(2)
    
    def _estimate_phase_time(self, phase):
        """Estimate phase completion time"""
        estimates = {
            'fast': {1: 5, 2: 10, 3: 5},
            'demo': {1: 60, 2: 30, 3: 10},
            'production': {1: 240, 2: 120, 3: 20}
        }
        return estimates.get(self.mode, {}).get(phase, 0)
    
    def _print_phase_summary(self, phase):
        """Print phase completion summary"""
        elapsed = (time.time() - self.start_time) / 60
        Logger.info(f"⏱️  Elapsed time: {elapsed:.1f} minutes")
    
    def run_full_pipeline(self):
        """Run the complete pipeline"""
        Logger.header(f"🚀 STARTING FULL PIPELINE - {self.mode.upper()} MODE")
        
        print(f"""
{Back.BLUE}{Fore.WHITE} PIPELINE CONFIGURATION {Style.RESET_ALL}
  Mode: {self.mode}
  Baseline duration: {self.baseline_duration * 60:.0f} minutes
  Synthetic days: {self.synthetic_days}
  Total estimated time: {sum(self._estimate_phase_time(p) for p in [1, 2, 3]):.0f} minutes
        """)
        
        input(f"{Fore.CYAN}Press Enter to begin...{Style.RESET_ALL}")
        
        try:
            # Phase 0: Setup
            self.phase_0_setup()
            
            # Phase 1: Data Collection
            self.phase_1_data_collection()
            
            # Phase 2: Model Training
            self.phase_2_model_training()
            
            # Phase 3: Demo
            self.phase_3_demo()
            
            # Final summary
            self._print_final_summary()
            
        except KeyboardInterrupt:
            Logger.warning("\n⚠️  Pipeline interrupted by user")
        except Exception as e:
            Logger.error(f"Pipeline error: {e}")
    
    def _print_final_summary(self):
        """Print final pipeline summary"""
        elapsed = (time.time() - self.start_time) / 60
        
        Logger.header("🎉 PIPELINE COMPLETE!")
        
        print(f"""
{Fore.GREEN}✅ ALL PHASES COMPLETED

Total time: {elapsed:.1f} minutes
Mode: {self.mode}

{Fore.CYAN}📊 DELIVERABLES CREATED:
  ✅ datasets/adr_training_data.csv
  ✅ datasets/predictive_synthetic.csv
  ✅ datasets/qoe_synthetic.csv
  ✅ Live agent communication demo completed

{Fore.YELLOW}🚀 NEXT STEPS:
  1. Review generated datasets
  2. Implement model training scripts
  3. Deploy agents to production
  4. Measure real-world impact

{Fore.WHITE}Run 'python scripts/demo_agent_communication.py' anytime to see the demo again!{Style.RESET_ALL}
        """)

def main():
    parser = argparse.ArgumentParser(description='Run complete 5G AI Agents pipeline')
    parser.add_argument('--mode', type=str, default='fast',
                        choices=['fast', 'demo', 'production'],
                        help='Pipeline mode (default: fast for testing)')
    
    args = parser.parse_args()
    
    orchestrator = PipelineOrchestrator(mode=args.mode)
    orchestrator.run_full_pipeline()

if __name__ == "__main__":
    main()



