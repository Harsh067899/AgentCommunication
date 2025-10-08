"""Base Agent Class with Redis Communication"""
import json
import time
import redis
import joblib
from datetime import datetime
from abc import ABC, abstractmethod

try:
    import tensorflow as tf
    TF_AVAILABLE = True
except:
    TF_AVAILABLE = False

class BaseAgent(ABC):
    def __init__(self, agent_name, model_path=None, redis_host='localhost', redis_port=6379):
        self.agent_name = agent_name
        self.model_path = model_path
        self.model = None
        self.state = {}
        self.message_counter = 0
        
        # Redis connection
        try:
            self.redis = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)
            self.pubsub = self.redis.pubsub()
            self.redis_available = True
        except:
            self.redis_available = False
            print(f"[{self.agent_name}] Redis not available, running in standalone mode")
        
        # Load model if path provided
        if model_path:
            self.load_model(model_path)
    
    def load_model(self, path):
        """Load trained model"""
        try:
            if path.endswith('.pkl'):
                self.model = joblib.load(path)
            elif path.endswith('.h5') and TF_AVAILABLE:
                self.model = tf.keras.models.load_model(path)
            elif path.endswith('.pth'):
                import torch
                self.model = torch.load(path)
            print(f"[{self.agent_name}] Model loaded: {path}")
        except Exception as e:
            print(f"[{self.agent_name}] Model load error: {e}")
    
    def subscribe(self, channels):
        """Subscribe to Redis channels"""
        if self.redis_available:
            self.pubsub.subscribe(*channels)
    
    def publish(self, channel, message):
        """Publish message to Redis channel"""
        if self.redis_available:
            message['message_id'] = self.generate_message_id()
            message['timestamp'] = datetime.now().isoformat()
            message['source_agent'] = self.agent_name
            self.redis.publish(channel, json.dumps(message))
            return True
        return False
    
    def listen(self, timeout=1):
        """Listen for messages (non-blocking)"""
        if not self.redis_available:
            return None
        
        message = self.pubsub.get_message(timeout=timeout)
        if message and message['type'] == 'message':
            try:
                return json.loads(message['data'])
            except:
                pass
        return None
    
    def generate_message_id(self):
        """Generate unique message ID"""
        self.message_counter += 1
        return f"{self.agent_name}_{int(time.time())}_{self.message_counter}"
    
    @abstractmethod
    def collect_data(self):
        """Collect data for inference (must implement)"""
        pass
    
    @abstractmethod
    def make_decision(self, data):
        """Make decision based on data (must implement)"""
        pass
    
    def run_once(self):
        """Single iteration"""
        # Collect data
        data = self.collect_data()
        
        # Make decision
        decision = self.make_decision(data)
        
        # Publish if decision made
        if decision:
            self.publish('agents.proposals', decision)
        
        # Process incoming messages
        message = self.listen()
        if message:
            self.handle_message(message)
        
        return decision
    
    def run(self, interval=5):
        """Main loop"""
        print(f"[{self.agent_name}] Starting (interval: {interval}s)")
        try:
            while True:
                self.run_once()
                time.sleep(interval)
        except KeyboardInterrupt:
            print(f"[{self.agent_name}] Stopped")
    
    def handle_message(self, message):
        """Handle incoming message (override if needed)"""
        pass



