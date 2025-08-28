"""
Configuration Manager - Handle application settings
"""

import configparser
import os
from typing import Optional

class ConfigManager:
    def __init__(self, config_file: str = "config.ini"):
        self.config_file = config_file
        self.config = configparser.ConfigParser()
        self.load_config()
    
    def load_config(self):
        """Load configuration from file or create default"""
        if os.path.exists(self.config_file):
            self.config.read(self.config_file)
        else:
            self.create_default_config()
    
    def create_default_config(self):
        """Create default configuration"""
        self.config['HP'] = {
            'enabled': 'True',
            'threshold': '50',
            'key': 'F1'
        }
        
        self.config['MANA'] = {
            'enabled': 'True',
            'threshold': '30',
            'key': 'F2'
        }
        
        self.config['GENERAL'] = {
            'scan_interval': '0.5',
            'process_name': 'client.exe',
            'auto_attach': 'True'
        }
        
        self.save_config()
    
    def save_config(self):
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                self.config.write(f)
            return True
        except Exception as e:
            print(f"Error saving config: {str(e)}")
            return False
    
    # HP Settings
    def get_hp_threshold(self) -> float:
        """Get HP threshold percentage"""
        return self.config.getfloat('HP', 'threshold', fallback=50.0)
    
    def set_hp_threshold(self, value: float):
        """Set HP threshold percentage"""
        self.config.set('HP', 'threshold', str(value))
    
    def get_hp_key(self) -> str:
        """Get HP healing key"""
        return self.config.get('HP', 'key', fallback='F1')
    
    def set_hp_key(self, key: str):
        """Set HP healing key"""
        self.config.set('HP', 'key', key)
    
    def is_hp_enabled(self) -> bool:
        """Check if HP monitoring is enabled"""
        return self.config.getboolean('HP', 'enabled', fallback=True)
    
    def set_hp_enabled(self, enabled: bool):
        """Enable/disable HP monitoring"""
        self.config.set('HP', 'enabled', str(enabled))
    
    # Mana Settings
    def get_mana_threshold(self) -> float:
        """Get Mana threshold percentage"""
        return self.config.getfloat('MANA', 'threshold', fallback=30.0)
    
    def set_mana_threshold(self, value: float):
        """Set Mana threshold percentage"""
        self.config.set('MANA', 'threshold', str(value))
    
    def get_mana_key(self) -> str:
        """Get Mana restoration key"""
        return self.config.get('MANA', 'key', fallback='F2')
    
    def set_mana_key(self, key: str):
        """Set Mana restoration key"""
        self.config.set('MANA', 'key', key)
    
    def is_mana_enabled(self) -> bool:
        """Check if Mana monitoring is enabled"""
        return self.config.getboolean('MANA', 'enabled', fallback=True)
    
    def set_mana_enabled(self, enabled: bool):
        """Enable/disable Mana monitoring"""
        self.config.set('MANA', 'enabled', str(enabled))
    
    # General Settings
    def get_scan_interval(self) -> float:
        """Get memory scan interval in seconds"""
        return self.config.getfloat('GENERAL', 'scan_interval', fallback=0.5)
    
    def set_scan_interval(self, interval: float):
        """Set memory scan interval in seconds"""
        self.config.set('GENERAL', 'scan_interval', str(interval))
    
    def get_process_name(self) -> str:
        """Get target process name"""
        return self.config.get('GENERAL', 'process_name', fallback='client.exe')
    
    def set_process_name(self, name: str):
        """Set target process name"""
        self.config.set('GENERAL', 'process_name', name)
    
    def is_auto_attach_enabled(self) -> bool:
        """Check if auto-attach is enabled"""
        return self.config.getboolean('GENERAL', 'auto_attach', fallback=True)
    
    def set_auto_attach_enabled(self, enabled: bool):
        """Enable/disable auto-attach"""
        self.config.set('GENERAL', 'auto_attach', str(enabled))
