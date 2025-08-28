"""
Key Simulator - Windows 11 compatible keyboard input simulation
"""

import time
from pynput.keyboard import Key, Controller
import threading

class KeySimulator:
    def __init__(self):
        self.keyboard = Controller()
        self.last_key_time = {}
        self.cooldown_period = 1.0  # Minimum time between same key presses
        self.lock = threading.Lock()
    
    def send_key(self, key_string: str):
        """Send a key press with cooldown protection"""
        with self.lock:
            current_time = time.time()
            
            # Check cooldown
            if key_string in self.last_key_time:
                if current_time - self.last_key_time[key_string] < self.cooldown_period:
                    return False
            
            try:
                # Handle special keys
                if key_string.lower() in ['f1', 'f2', 'f3', 'f4', 'f5', 'f6', 'f7', 'f8', 'f9', 'f10', 'f11', 'f12']:
                    key_obj = getattr(Key, key_string.lower())
                elif key_string.lower() == 'space':
                    key_obj = Key.space
                elif key_string.lower() == 'enter':
                    key_obj = Key.enter
                elif key_string.lower() == 'ctrl':
                    key_obj = Key.ctrl
                elif key_string.lower() == 'alt':
                    key_obj = Key.alt
                elif key_string.lower() == 'shift':
                    key_obj = Key.shift
                elif key_string.lower() == 'tab':
                    key_obj = Key.tab
                elif key_string.lower() == 'esc':
                    key_obj = Key.esc
                else:
                    # Regular character
                    key_obj = key_string.lower()
                
                # Send the key press
                self.keyboard.press(key_obj)
                time.sleep(0.05)  # Short delay
                self.keyboard.release(key_obj)
                
                # Update cooldown timer
                self.last_key_time[key_string] = current_time
                return True
                
            except Exception as e:
                print(f"Error sending key {key_string}: {str(e)}")
                return False
    
    def send_key_combination(self, keys: list):
        """Send a combination of keys (e.g., Ctrl+C)"""
        with self.lock:
            try:
                # Press all keys
                key_objects = []
                for key_string in keys:
                    if key_string.lower() in ['ctrl', 'alt', 'shift']:
                        key_obj = getattr(Key, key_string.lower())
                    else:
                        key_obj = key_string.lower()
                    
                    key_objects.append(key_obj)
                    self.keyboard.press(key_obj)
                
                time.sleep(0.05)
                
                # Release all keys in reverse order
                for key_obj in reversed(key_objects):
                    self.keyboard.release(key_obj)
                
                return True
                
            except Exception as e:
                print(f"Error sending key combination {keys}: {str(e)}")
                return False
    
    def test_key(self, key_string: str) -> bool:
        """Test if a key can be sent (for configuration validation)"""
        try:
            return self.send_key(key_string)
        except:
            return False
