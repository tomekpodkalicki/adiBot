"""
Tibi Souls of Elysium Bot - Main Application
Windows 11 compatible HP/Mana monitoring bot with memory scanning
"""

import sys
import os
import ctypes
import threading
import time
from tkinter import messagebox

from gui import BotGUI
from game_monitor import GameMonitor
from config_manager import ConfigManager
from utils import is_admin, run_as_admin

class TibiBot:
    def __init__(self):
        self.config_manager = ConfigManager()
        self.game_monitor = None
        self.gui = None
        self.running = False
        
    def check_admin_privileges(self):
        """Check if running with admin privileges, required for memory access"""
        if not is_admin():
            result = messagebox.askyesno(
                "Administrator Privileges Required",
                "This application requires administrator privileges to access game memory.\n"
                "Would you like to restart as administrator?"
            )
            if result:
                run_as_admin()
            return False
        return True
    
    def start_monitoring(self):
        """Start the game monitoring thread"""
        if self.game_monitor and not self.running:
            self.running = True
            monitor_thread = threading.Thread(
                target=self.game_monitor.start_monitoring,
                daemon=True
            )
            monitor_thread.start()
            return True
        return False
    
    def stop_monitoring(self):
        """Stop the game monitoring"""
        if self.game_monitor:
            self.running = False
            self.game_monitor.stop_monitoring()
    
    def run(self):
        """Main application entry point"""
        # Check for admin privileges
        if not self.check_admin_privileges():
            return
        
        try:
            # Initialize game monitor
            self.game_monitor = GameMonitor(self.config_manager)
            
            # Initialize and run GUI
            self.gui = BotGUI(self)
            self.gui.run()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start application: {str(e)}")
            sys.exit(1)

if __name__ == "__main__":
    app = TibiBot()
    app.run()
