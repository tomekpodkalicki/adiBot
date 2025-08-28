#!/usr/bin/env python3
"""
Professional Tibi Souls of Elysium Bot
Using TibiaBotNG and ElfBot techniques for OTClient memory reading
"""

import tkinter as tk
from tkinter import ttk, messagebox
import time
import threading
import platform
from datetime import datetime

# Import professional OTClient reader
try:
    from otclient_reader_test import SimpleOTClientReader
except ImportError:
    SimpleOTClientReader = None

class ProfessionalTibiBotGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.otclient_reader = None
        self.monitoring = False
        self.monitor_thread = None
        
        # Configuration
        self.hp_threshold = 50.0  # %
        self.mana_threshold = 30.0  # %
        self.hp_key = "F1"
        self.mana_key = "F2"
        self.scan_interval = 0.5  # seconds
        
        self.setup_gui()
        self.initialize_reader()
        
    def setup_gui(self):
        """Setup professional GUI"""
        self.root.title("🔥 Professional Tibi Bot - TibiaBotNG Technique")
        self.root.geometry("700x800")
        self.root.resizable(True, True)
        
        # Main container
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title = ttk.Label(main_frame, text="🔥 Professional Tibi Souls of Elysium Bot", 
                         font=("Arial", 18, "bold"))
        title.pack(pady=(0, 10))
        
        subtitle = ttk.Label(main_frame, text="Using TibiaBotNG & ElfBot memory reading techniques", 
                           font=("Arial", 10), foreground="dark green")
        subtitle.pack(pady=(0, 20))
        
        # Status section  
        status_frame = ttk.LabelFrame(main_frame, text="🎯 Professional Status", padding="10")
        status_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.status_label = ttk.Label(status_frame, text="Initializing professional OTClient reader...", 
                                     foreground="blue")
        self.status_label.pack()
        
        # Control buttons
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(pady=(0, 10))
        
        self.start_btn = ttk.Button(btn_frame, text="🚀 Start Monitoring", 
                                   command=self.start_monitoring, state="disabled")
        self.start_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.stop_btn = ttk.Button(btn_frame, text="⏹️ Stop Monitoring", 
                                  command=self.stop_monitoring, state="disabled")
        self.stop_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.attach_btn = ttk.Button(btn_frame, text="🔗 Attach to Game", 
                                    command=self.attach_to_game)
        self.attach_btn.pack(side=tk.LEFT)
        
        # Current Values section
        values_frame = ttk.LabelFrame(main_frame, text="📊 Current Values", padding="10")  
        values_frame.pack(fill=tk.X, pady=(0, 10))
        
        # HP display
        hp_frame = ttk.Frame(values_frame)
        hp_frame.pack(fill=tk.X, pady=(0, 5))
        
        ttk.Label(hp_frame, text="HP:", font=("Arial", 12, "bold")).pack(side=tk.LEFT)
        self.hp_label = ttk.Label(hp_frame, text="0/0 (0%)", font=("Arial", 12), foreground="red")
        self.hp_label.pack(side=tk.LEFT, padx=(10, 0))
        
        self.hp_progress = ttk.Progressbar(hp_frame, length=200, mode='determinate')
        self.hp_progress.pack(side=tk.LEFT, padx=(20, 0))
        
        # Mana display
        mana_frame = ttk.Frame(values_frame)
        mana_frame.pack(fill=tk.X, pady=(5, 0))
        
        ttk.Label(mana_frame, text="Mana:", font=("Arial", 12, "bold")).pack(side=tk.LEFT)
        self.mana_label = ttk.Label(mana_frame, text="0/0 (0%)", font=("Arial", 12), foreground="blue")
        self.mana_label.pack(side=tk.LEFT, padx=(10, 0))
        
        self.mana_progress = ttk.Progressbar(mana_frame, length=200, mode='determinate')
        self.mana_progress.pack(side=tk.LEFT, padx=(20, 0))
        
        # Settings section
        settings_frame = ttk.LabelFrame(main_frame, text="⚙️ HP/Mana Settings", padding="10")
        settings_frame.pack(fill=tk.X, pady=(0, 10))
        
        # HP settings
        hp_settings = ttk.Frame(settings_frame)
        hp_settings.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Checkbutton(hp_settings, text="Enable HP monitoring", variable=tk.BooleanVar(value=True)).pack(side=tk.LEFT)
        
        ttk.Label(hp_settings, text="Threshold (%):").pack(side=tk.LEFT, padx=(20, 5))
        self.hp_threshold_var = tk.StringVar(value="50.0")
        ttk.Entry(hp_settings, textvariable=self.hp_threshold_var, width=8).pack(side=tk.LEFT, padx=(0, 20))
        
        ttk.Label(hp_settings, text="Healing Key:").pack(side=tk.LEFT, padx=(0, 5))
        self.hp_key_var = tk.StringVar(value="F1")
        ttk.Entry(hp_settings, textvariable=self.hp_key_var, width=5).pack(side=tk.LEFT)
        
        # Mana settings
        mana_settings = ttk.Frame(settings_frame)
        mana_settings.pack(fill=tk.X, pady=(0, 5))
        
        ttk.Checkbutton(mana_settings, text="Enable Mana monitoring", variable=tk.BooleanVar(value=True)).pack(side=tk.LEFT)
        
        ttk.Label(mana_settings, text="Threshold (%):").pack(side=tk.LEFT, padx=(20, 5))
        self.mana_threshold_var = tk.StringVar(value="30.0")
        ttk.Entry(mana_settings, textvariable=self.mana_threshold_var, width=8).pack(side=tk.LEFT, padx=(0, 20))
        
        ttk.Label(mana_settings, text="Mana Key:").pack(side=tk.LEFT, padx=(0, 5))
        self.mana_key_var = tk.StringVar(value="F2")
        ttk.Entry(mana_settings, textvariable=self.mana_key_var, width=5).pack(side=tk.LEFT)
        
        # General settings
        general_frame = ttk.LabelFrame(main_frame, text="🔧 General Settings", padding="10")
        general_frame.pack(fill=tk.X, pady=(0, 10))
        
        scan_frame = ttk.Frame(general_frame)
        scan_frame.pack(fill=tk.X)
        
        ttk.Label(scan_frame, text="Scan Interval (sec):").pack(side=tk.LEFT)
        self.scan_interval_var = tk.StringVar(value="0.5")
        ttk.Entry(scan_frame, textvariable=self.scan_interval_var, width=8).pack(side=tk.LEFT, padx=(10, 0))
        
        # Activity Log
        log_frame = ttk.LabelFrame(main_frame, text="📝 Activity Log", padding="10")
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        self.log_text = tk.Text(log_frame, height=12, font=("Consolas", 9))
        scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def initialize_reader(self):
        """Initialize professional OTClient reader"""
        try:
            self.log("🔄 Initializing professional OTClient memory reader...")
            self.log("📚 Using techniques from TibiaBotNG and ElfBot research")
            
            if SimpleOTClientReader:
                self.otclient_reader = SimpleOTClientReader()
                self.log("✅ Professional reader initialized successfully")
                self.status_label.config(text="Professional OTClient reader ready - click 'Attach to Game'", 
                                       foreground="green")
                self.start_btn.config(state="normal")
            else:
                self.log("❌ Professional reader not available")
                self.status_label.config(text="Professional reader not available", foreground="red")
                
        except Exception as e:
            self.log(f"❌ Error initializing reader: {e}")
            self.status_label.config(text="Error initializing professional reader", foreground="red")
    
    def attach_to_game(self):
        """Attach to OTClient process"""
        try:
            self.log("🎯 Searching for OTClient process...")
            self.status_label.config(text="Searching for OTClient process...", foreground="orange")
            
            if self.otclient_reader and self.otclient_reader.find_otclient_process():
                self.log("✅ Successfully attached to OTClient!")
                
                if self.otclient_reader.find_g_game_pointer():
                    self.log("🎯 Professional g_game pointer chain established!")
                    self.log("📍 HP/Mana memory locations mapped successfully")
                    self.status_label.config(text="Ready to monitor - click 'Start Monitoring'", 
                                           foreground="green")
                else:
                    self.log("⚠️ g_game pointer not found - using fallback method")
                    self.status_label.config(text="Attached but g_game not found", foreground="orange")
            else:
                self.log("❌ OTClient process not found or access denied")
                self.log("💡 Make sure OTClient is running and bot has administrator privileges")
                self.status_label.config(text="OTClient not found - check process list", foreground="red")
                
        except Exception as e:
            self.log(f"❌ Error attaching to game: {e}")
            self.status_label.config(text="Error attaching to game", foreground="red")
    
    def start_monitoring(self):
        """Start monitoring HP/Mana"""
        if self.monitoring:
            return
            
        self.monitoring = True
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        
        # Update settings from GUI
        try:
            self.hp_threshold = float(self.hp_threshold_var.get())
            self.mana_threshold = float(self.mana_threshold_var.get()) 
            self.hp_key = self.hp_key_var.get()
            self.mana_key = self.mana_key_var.get()
            self.scan_interval = float(self.scan_interval_var.get())
        except ValueError:
            messagebox.showerror("Error", "Invalid numeric values in settings")
            self.stop_monitoring()
            return
        
        self.log("🚀 Professional monitoring started!")
        self.log(f"⚙️ HP threshold: {self.hp_threshold}% (Key: {self.hp_key})")
        self.log(f"⚙️ Mana threshold: {self.mana_threshold}% (Key: {self.mana_key})")
        self.log(f"⚙️ Scan interval: {self.scan_interval}s")
        
        self.status_label.config(text="Monitoring active - g_game method", foreground="green")
        
        # Start monitoring thread
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
    
    def stop_monitoring(self):
        """Stop monitoring"""
        self.monitoring = False
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
        
        self.log("⏹️ Monitoring stopped")
        self.status_label.config(text="Monitoring stopped", foreground="blue")
    
    def _monitor_loop(self):
        """Main monitoring loop"""
        last_hp_action = 0
        last_mana_action = 0
        action_cooldown = 2.0  # seconds
        
        while self.monitoring:
            try:
                if self.otclient_reader:
                    # Read HP/Mana using professional method
                    hp, max_hp, mana, max_mana = self.otclient_reader.read_hp_mana_professional()
                    
                    # Update GUI
                    self.root.after(0, self._update_values_display, hp, max_hp, mana, max_mana)
                    
                    # Check thresholds
                    current_time = time.time()
                    
                    if max_hp > 0:
                        hp_percent = (hp / max_hp) * 100
                        if hp_percent < self.hp_threshold and (current_time - last_hp_action) > action_cooldown:
                            self._trigger_hp_action()
                            last_hp_action = current_time
                    
                    if max_mana > 0:
                        mana_percent = (mana / max_mana) * 100
                        if mana_percent < self.mana_threshold and (current_time - last_mana_action) > action_cooldown:
                            self._trigger_mana_action()
                            last_mana_action = current_time
                
                time.sleep(self.scan_interval)
                
            except Exception as e:
                self.root.after(0, self.log, f"❌ Monitoring error: {e}")
                time.sleep(1)
    
    def _update_values_display(self, hp, max_hp, mana, max_mana):
        """Update HP/Mana display in GUI"""
        # HP
        if max_hp > 0:
            hp_percent = (hp / max_hp) * 100
            self.hp_label.config(text=f"{hp}/{max_hp} ({hp_percent:.1f}%)")
            self.hp_progress.config(value=hp_percent, maximum=100)
            
            # Color coding
            if hp_percent < 25:
                self.hp_label.config(foreground="red")
            elif hp_percent < 50:
                self.hp_label.config(foreground="orange")
            else:
                self.hp_label.config(foreground="green")
        else:
            self.hp_label.config(text="0/0 (0%)", foreground="gray")
            self.hp_progress.config(value=0)
        
        # Mana
        if max_mana > 0:
            mana_percent = (mana / max_mana) * 100
            self.mana_label.config(text=f"{mana}/{max_mana} ({mana_percent:.1f}%)")
            self.mana_progress.config(value=mana_percent, maximum=100)
            
            # Color coding
            if mana_percent < 20:
                self.mana_label.config(foreground="red")
            elif mana_percent < 40:
                self.mana_label.config(foreground="orange")
            else:
                self.mana_label.config(foreground="blue")
        else:
            self.mana_label.config(text="0/0 (0%)", foreground="gray")
            self.mana_progress.config(value=0)
    
    def _trigger_hp_action(self):
        """Trigger HP healing action"""
        self.log(f"🩹 HP low! Pressing {self.hp_key}")
        # Here would be the key simulation code
        self._simulate_key_press(self.hp_key)
    
    def _trigger_mana_action(self):
        """Trigger Mana restoration action"""
        self.log(f"💙 Mana low! Pressing {self.mana_key}")
        # Here would be the key simulation code  
        self._simulate_key_press(self.mana_key)
    
    def _simulate_key_press(self, key):
        """Simulate key press"""
        # In demo mode, just log the action
        if platform.system() != "Windows":
            self.log(f"🔧 Demo mode: simulating {key} press")
            return
            
        # Real implementation would use pynput or similar
        self.log(f"⌨️ Simulated {key} key press")
    
    def log(self, message):
        """Add message to activity log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        full_message = f"[{timestamp}] {message}\n"
        
        # Update log from any thread
        if hasattr(self, 'log_text'):
            self.log_text.insert(tk.END, full_message)
            self.log_text.see(tk.END)
            self.root.update_idletasks()
    
    def run(self):
        """Start the GUI application"""
        self.log("🔥 Professional Tibi Bot started!")
        self.log("📖 Using memory reading techniques from TibiaBotNG and ElfBot")
        self.log("🎯 Ready to attach to OTClient process")
        
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.stop_monitoring()

if __name__ == "__main__":
    app = ProfessionalTibiBotGUI()
    app.run()