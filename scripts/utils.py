"""
Utility functions for 5G AI Agents Network
Common functions used across all scripts
"""

import requests
import time
import json
import pandas as pd
import numpy as np
from datetime import datetime
from colorama import Fore, Back, Style, init

# Initialize colorama for colored terminal output
init(autoreset=True)

# Configuration
FASTAPI_BASE_URL = "http://13.204.169.29:9998"
PROMETHEUS_BASE_URL = "http://13.204.169.29:9999"

class NetworkMonitor:
    """Monitor 5G network metrics"""
    
    def __init__(self, base_url=FASTAPI_BASE_URL):
        self.base_url = base_url
        
    def get_real_time_metrics(self):
        """Get current metrics from FastAPI gateway"""
        try:
            response = requests.get(f"{self.base_url}/metrics/real-time", timeout=5)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"{Fore.RED}❌ API Error: {response.status_code}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"{Fore.RED}❌ Connection Error: {e}")
            return None
    
    def inject_anomaly(self, anomaly_type, duration_seconds=60, intensity=0.8):
        """Inject synthetic anomaly into the network"""
        try:
            payload = {
                "anomaly_type": anomaly_type,
                "duration_seconds": duration_seconds,
                "intensity": intensity
            }
            response = requests.post(
                f"{self.base_url}/anomaly/inject",
                json=payload,
                timeout=10
            )
            if response.status_code == 200:
                print(f"{Fore.GREEN}✅ Injected {anomaly_type} for {duration_seconds}s")
                return True
            else:
                print(f"{Fore.RED}❌ Injection failed: {response.status_code}")
                return False
        except requests.exceptions.RequestException as e:
            print(f"{Fore.RED}❌ Injection error: {e}")
            return False

class MetricsCalculator:
    """Calculate derived metrics"""
    
    def __init__(self):
        self.last_registrations = 0
        self.last_timestamp = None
        self.registration_history = []
        
    def calculate_registration_rate(self, total_registrations):
        """Calculate registrations per minute"""
        now = time.time()
        
        if self.last_timestamp is None:
            self.last_timestamp = now
            self.last_registrations = total_registrations
            return 0.0
        
        time_diff = now - self.last_timestamp
        reg_diff = total_registrations - self.last_registrations
        
        if time_diff > 0:
            rate = (reg_diff / time_diff) * 60  # per minute
        else:
            rate = 0.0
        
        self.last_timestamp = now
        self.last_registrations = total_registrations
        
        return max(0.0, rate)
    
    def calculate_session_success_rate(self, successful, total):
        """Calculate session establishment success rate"""
        if total == 0:
            return 100.0
        return (successful / total) * 100

class Logger:
    """Pretty console logger"""
    
    @staticmethod
    def info(message):
        print(f"{Fore.CYAN}ℹ️  {message}")
    
    @staticmethod
    def success(message):
        print(f"{Fore.GREEN}✅ {message}")
    
    @staticmethod
    def warning(message):
        print(f"{Fore.YELLOW}⚠️  {message}")
    
    @staticmethod
    def error(message):
        print(f"{Fore.RED}❌ {message}")
    
    @staticmethod
    def agent(agent_name, message):
        colors = {
            "ADR": Fore.RED,
            "Predictive": Fore.BLUE,
            "Experience": Fore.GREEN,
            "INO": Fore.MAGENTA,
            "Coordinator": Fore.YELLOW,
            "Executor": Fore.CYAN,
            "Explainability": Fore.WHITE
        }
        color = colors.get(agent_name, Fore.WHITE)
        print(f"{color}🤖 [{agent_name}-Agent] {message}")
    
    @staticmethod
    def header(message):
        print(f"\n{Back.BLUE}{Fore.WHITE} {message} {Style.RESET_ALL}\n")
    
    @staticmethod
    def section(message):
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.CYAN}{message}")
        print(f"{Fore.CYAN}{'='*60}\n")

class DataValidator:
    """Validate dataset quality"""
    
    @staticmethod
    def validate_csv(filepath, expected_rows=None, expected_cols=None):
        """Validate CSV file"""
        try:
            df = pd.read_csv(filepath)
            
            # Check if file exists and has data
            if df.empty:
                Logger.error(f"{filepath} is empty!")
                return False
            
            # Check row count
            if expected_rows and len(df) < expected_rows:
                Logger.warning(f"{filepath} has {len(df)} rows (expected {expected_rows})")
            
            # Check column count
            if expected_cols and len(df.columns) != expected_cols:
                Logger.error(f"{filepath} has {len(df.columns)} columns (expected {expected_cols})")
                return False
            
            # Check for missing values
            missing = df.isnull().sum().sum()
            if missing > 0:
                Logger.warning(f"{filepath} has {missing} missing values")
            
            Logger.success(f"{filepath}: {len(df)} rows, {len(df.columns)} columns ✅")
            return True
            
        except Exception as e:
            Logger.error(f"Error validating {filepath}: {e}")
            return False
    
    @staticmethod
    def validate_json(filepath, expected_items=None):
        """Validate JSON file"""
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            if isinstance(data, list):
                count = len(data)
            elif isinstance(data, dict):
                count = 1
            else:
                Logger.error(f"{filepath} has invalid format")
                return False
            
            if expected_items and count < expected_items:
                Logger.warning(f"{filepath} has {count} items (expected {expected_items})")
            
            Logger.success(f"{filepath}: {count} items ✅")
            return True
            
        except Exception as e:
            Logger.error(f"Error validating {filepath}: {e}")
            return False

class ProgressBar:
    """Simple progress bar"""
    
    def __init__(self, total, description="Progress"):
        self.total = total
        self.current = 0
        self.description = description
        
    def update(self, increment=1):
        self.current += increment
        percent = (self.current / self.total) * 100
        bar_length = 40
        filled = int(bar_length * self.current / self.total)
        bar = '█' * filled + '░' * (bar_length - filled)
        
        print(f"\r{Fore.CYAN}{self.description}: {bar} {percent:.1f}% ({self.current}/{self.total})", end='')
        
        if self.current >= self.total:
            print()  # New line when complete

def ping_latency(host="13.204.169.29", count=5):
    """Measure network latency using ping"""
    import subprocess
    import platform
    
    # Platform-specific ping command
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    
    try:
        output = subprocess.check_output(
            ['ping', param, str(count), host],
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            timeout=10
        )
        
        # Parse average latency
        if 'Average' in output or 'avg' in output:
            # Windows: Average = XXms
            # Linux: rtt min/avg/max/mdev = X/Y/Z/W ms
            import re
            match = re.search(r'(Average|avg)[^\d]+([\d.]+)', output, re.IGNORECASE)
            if match:
                return float(match.group(2))
        
        return 15.0  # Default if parsing fails
        
    except Exception:
        return 15.0  # Default on error

def measure_packet_loss(host="13.204.169.29", count=10):
    """Measure packet loss percentage"""
    import subprocess
    import platform
    
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    
    try:
        output = subprocess.check_output(
            ['ping', param, str(count), host],
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            timeout=15
        )
        
        # Parse packet loss
        import re
        match = re.search(r'(\d+)% (packet )?loss', output, re.IGNORECASE)
        if match:
            return float(match.group(1))
        
        return 0.0  # No loss if parsing fails
        
    except Exception:
        return 0.0

def format_timestamp():
    """Get formatted timestamp"""
    return datetime.now().isoformat()

def save_checkpoint(data, filepath):
    """Save checkpoint data to file"""
    try:
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        Logger.success(f"Checkpoint saved: {filepath}")
    except Exception as e:
        Logger.error(f"Failed to save checkpoint: {e}")

def load_checkpoint(filepath):
    """Load checkpoint data from file"""
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except Exception as e:
        Logger.error(f"Failed to load checkpoint: {e}")
        return None

if __name__ == "__main__":
    # Test utilities
    Logger.header("Testing Utilities")
    
    # Test network monitor
    Logger.section("Testing Network Monitor")
    monitor = NetworkMonitor()
    metrics = monitor.get_real_time_metrics()
    if metrics:
        Logger.success(f"Current active UEs: {metrics.get('active_ues', 'N/A')}")
        Logger.success(f"CPU usage: {metrics.get('cpu_usage', 'N/A')}%")
    
    # Test latency measurement
    Logger.section("Testing Latency Measurement")
    latency = ping_latency()
    Logger.info(f"Average latency: {latency:.2f}ms")
    
    # Test packet loss
    Logger.section("Testing Packet Loss Measurement")
    loss = measure_packet_loss()
    Logger.info(f"Packet loss: {loss:.1f}%")
    
    Logger.header("✅ All utilities tested!")



