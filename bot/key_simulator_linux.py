"""
Key Simulator - Linux compatibility layer for demo purposes
This is a mock implementation for demonstration on Linux/Replit
"""

import time
from typing import Dict

class KeySimulator:
    def __init__(self):
        self.last_press_time: Dict[str, float] = {}
        self.cooldown = 2.0  # 2 second cooldown between key presses
        
        print("[DEMO] Key Simulator initialized (Linux demo mode)")
    
    def send_key(self, key: str) -> bool:
        """Simulate sending a key press"""
        
        # Check cooldown
        current_time = time.time()
        if key in self.last_press_time:
            if current_time - self.last_press_time[key] < self.cooldown:
                return False
        
        # Simulate key press
        self.last_press_time[key] = current_time
        print(f"[DEMO] Simulated key press: {key}")
        
        return True
    
    def is_key_ready(self, key: str) -> bool:
        """Check if key is ready to be pressed (not on cooldown)"""
        current_time = time.time()
        if key not in self.last_press_time:
            return True
        
        return current_time - self.last_press_time[key] >= self.cooldown
    
    def set_cooldown(self, seconds: float):
        """Set cooldown time between key presses"""
        self.cooldown = seconds
        print(f"[DEMO] Key cooldown set to {seconds} seconds")