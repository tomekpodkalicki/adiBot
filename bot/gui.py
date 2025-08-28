"""
GUI Application - Windows 11 compatible interface
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import time
from datetime import datetime

class BotGUI:
    def __init__(self, bot_instance):
        self.bot = bot_instance
        self.root = tk.Tk()
        self.setup_window()
        self.create_widgets()
        self.setup_callbacks()
        
        # Status and values tracking
        self.is_monitoring = False
        self.last_update_time = time.time()
        
    def setup_window(self):
        """Configure main window"""
        self.root.title("Tibi Souls of Elysium Bot")
        self.root.geometry("600x700")
        self.root.resizable(True, True)
        
        # Set Windows 11 compatible icon (if available)
        try:
            self.root.iconbitmap("icon.ico")
        except:
            pass  # Icon file not available
        
        # Configure style for Windows 11
        style = ttk.Style()
        style.theme_use('winnative')
    
    def create_widgets(self):
        """Create all GUI widgets"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky="wens")
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        row = 0
        
        # Title
        title_label = ttk.Label(main_frame, text="Tibi Souls of Elysium Bot", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=row, column=0, columnspan=3, pady=(0, 20))
        row += 1
        
        # Status section
        status_frame = ttk.LabelFrame(main_frame, text="Status", padding="10")
        status_frame.grid(row=row, column=0, columnspan=3, sticky="we", pady=(0, 10))
        status_frame.columnconfigure(0, weight=1)
        row += 1
        
        self.status_label = ttk.Label(status_frame, text="Professional OTClient reader ready (TibiaBotNG technique)", 
                                     foreground="blue")
        self.status_label.grid(row=0, column=0, sticky="we")
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=row, column=0, columnspan=3, pady=(0, 10))
        row += 1
        
        self.start_button = ttk.Button(button_frame, text="Start Monitoring", 
                                      command=self.start_monitoring)
        self.start_button.pack(side=tk.LEFT, padx=(0, 5))
        
        self.stop_button = ttk.Button(button_frame, text="Stop Monitoring", 
                                     command=self.stop_monitoring, state="disabled")
        self.stop_button.pack(side=tk.LEFT, padx=(0, 5))
        
        self.attach_button = ttk.Button(button_frame, text="Attach to Game", 
                                       command=self.attach_to_game)
        self.attach_button.pack(side=tk.LEFT, padx=(0, 5))
        
        self.process_button = ttk.Button(button_frame, text="Set Process Name", 
                                        command=self.set_process_name)
        self.process_button.pack(side=tk.LEFT)
        
        # Values display section
        values_frame = ttk.LabelFrame(main_frame, text="Current Values", padding="10")
        values_frame.grid(row=row, column=0, columnspan=3, sticky="we", pady=(0, 10))
        values_frame.columnconfigure(1, weight=1)
        row += 1
        
        # HP display
        ttk.Label(values_frame, text="HP:").grid(row=0, column=0, sticky=tk.W)
        self.hp_label = ttk.Label(values_frame, text="0/0 (0%)", font=("Arial", 10, "bold"))
        self.hp_label.grid(row=0, column=1, sticky=tk.W, padx=(10, 0))
        
        self.hp_progressbar = ttk.Progressbar(values_frame, length=200, mode='determinate')
        self.hp_progressbar.grid(row=0, column=2, padx=(10, 0))
        
        # Mana display
        ttk.Label(values_frame, text="Mana:").grid(row=1, column=0, sticky=tk.W)
        self.mana_label = ttk.Label(values_frame, text="0/0 (0%)", font=("Arial", 10, "bold"))
        self.mana_label.grid(row=1, column=1, sticky=tk.W, padx=(10, 0))
        
        self.mana_progressbar = ttk.Progressbar(values_frame, length=200, mode='determinate')
        self.mana_progressbar.grid(row=1, column=2, padx=(10, 0))
        
        # HP Configuration
        hp_frame = ttk.LabelFrame(main_frame, text="HP Settings", padding="10")
        hp_frame.grid(row=row, column=0, columnspan=3, sticky="we", pady=(0, 10))
        hp_frame.columnconfigure(1, weight=1)
        row += 1
        
        self.hp_enabled_var = tk.BooleanVar(value=self.bot.config_manager.is_hp_enabled())
        ttk.Checkbutton(hp_frame, text="Enable HP monitoring", 
                       variable=self.hp_enabled_var, 
                       command=self.save_hp_settings).grid(row=0, column=0, columnspan=3, sticky=tk.W)
        
        ttk.Label(hp_frame, text="Threshold (%):").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        self.hp_threshold_var = tk.DoubleVar(value=self.bot.config_manager.get_hp_threshold())
        hp_threshold_spinbox = ttk.Spinbox(hp_frame, from_=1, to=99, 
                                          textvariable=self.hp_threshold_var,
                                          command=self.save_hp_settings, width=10)
        hp_threshold_spinbox.grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=(5, 0))
        
        ttk.Label(hp_frame, text="Healing Key:").grid(row=2, column=0, sticky=tk.W, pady=(5, 0))
        self.hp_key_var = tk.StringVar(value=self.bot.config_manager.get_hp_key())
        hp_key_entry = ttk.Entry(hp_frame, textvariable=self.hp_key_var, width=10)
        hp_key_entry.grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=(5, 0))
        hp_key_entry.bind('<FocusOut>', lambda e: self.save_hp_settings())
        
        # Mana Configuration
        mana_frame = ttk.LabelFrame(main_frame, text="Mana Settings", padding="10")
        mana_frame.grid(row=row, column=0, columnspan=3, sticky="we", pady=(0, 10))
        mana_frame.columnconfigure(1, weight=1)
        row += 1
        
        self.mana_enabled_var = tk.BooleanVar(value=self.bot.config_manager.is_mana_enabled())
        ttk.Checkbutton(mana_frame, text="Enable Mana monitoring", 
                       variable=self.mana_enabled_var,
                       command=self.save_mana_settings).grid(row=0, column=0, columnspan=3, sticky=tk.W)
        
        ttk.Label(mana_frame, text="Threshold (%):").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        self.mana_threshold_var = tk.DoubleVar(value=self.bot.config_manager.get_mana_threshold())
        mana_threshold_spinbox = ttk.Spinbox(mana_frame, from_=1, to=99,
                                            textvariable=self.mana_threshold_var,
                                            command=self.save_mana_settings, width=10)
        mana_threshold_spinbox.grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=(5, 0))
        
        ttk.Label(mana_frame, text="Mana Key:").grid(row=2, column=0, sticky=tk.W, pady=(5, 0))
        self.mana_key_var = tk.StringVar(value=self.bot.config_manager.get_mana_key())
        mana_key_entry = ttk.Entry(mana_frame, textvariable=self.mana_key_var, width=10)
        mana_key_entry.grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=(5, 0))
        mana_key_entry.bind('<FocusOut>', lambda e: self.save_mana_settings())
        
        # General Settings
        general_frame = ttk.LabelFrame(main_frame, text="General Settings", padding="10")
        general_frame.grid(row=row, column=0, columnspan=3, sticky="we", pady=(0, 10))
        general_frame.columnconfigure(1, weight=1)
        row += 1
        
        ttk.Label(general_frame, text="Scan Interval (sec):").grid(row=0, column=0, sticky=tk.W)
        self.scan_interval_var = tk.DoubleVar(value=self.bot.config_manager.get_scan_interval())
        scan_interval_spinbox = ttk.Spinbox(general_frame, from_=0.1, to=5.0, increment=0.1,
                                           textvariable=self.scan_interval_var,
                                           command=self.save_general_settings, width=10)
        scan_interval_spinbox.grid(row=0, column=1, sticky=tk.W, padx=(10, 0))
        
        # Log section
        log_frame = ttk.LabelFrame(main_frame, text="Activity Log", padding="10")
        log_frame.grid(row=row, column=0, columnspan=3, sticky="wens", pady=(0, 10))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(row, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=10, state=tk.DISABLED)
        self.log_text.grid(row=0, column=0, sticky="wens")
    
    def setup_callbacks(self):
        """Setup callbacks for the game monitor"""
        if self.bot.game_monitor:
            self.bot.game_monitor.set_callbacks(
                status_callback=self.update_status,
                values_callback=self.update_values
            )
    
    def start_monitoring(self):
        """Start monitoring"""
        if self.bot.start_monitoring():
            self.is_monitoring = True
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            self.log_message("Monitoring started")
        else:
            messagebox.showerror("Error", "Failed to start monitoring")
    
    def stop_monitoring(self):
        """Stop monitoring"""
        self.bot.stop_monitoring()
        self.is_monitoring = False
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        self.log_message("Monitoring stopped")
    
    def attach_to_game(self):
        """Manually attach to game process"""
        if self.bot.game_monitor:
            if self.bot.game_monitor.attach_to_process():
                self.log_message("Successfully attached to game process")
            else:
                messagebox.showerror("Error", "Failed to attach to game process")
    
    def set_process_name(self):
        """Set custom process name for game detection"""
        from tkinter.simpledialog import askstring
        
        current_name = self.bot.config_manager.get_process_name()
        
        new_name = askstring(
            "Set Process Name", 
            f"Current process name: {current_name}\n\n"
            "Enter the exact name of your game process\n"
            "(e.g., client.exe, tibia.exe, etc.):",
            initialvalue=current_name
        )
        
        if new_name and new_name.strip():
            if self.bot.game_monitor:
                self.bot.game_monitor.set_custom_process_name(new_name.strip())
                self.log_message(f"Set process name to: {new_name.strip()}")
                messagebox.showinfo("Success", f"Process name set to: {new_name.strip()}\n\nNow try 'Attach to Game' again.")
    
    def update_status(self, message: str):
        """Update status label (called from monitor thread)"""
        def update():
            self.status_label.config(text=message)
            self.log_message(message)
        
        self.root.after(0, update)
    
    def update_values(self, hp_current: int, hp_max: int, mana_current: int, mana_max: int):
        """Update HP/Mana values display (called from monitor thread)"""
        def update():
            # Update HP
            hp_percent = (hp_current / hp_max * 100) if hp_max > 0 else 0
            self.hp_label.config(text=f"{hp_current}/{hp_max} ({hp_percent:.1f}%)")
            self.hp_progressbar['value'] = hp_percent
            
            # Update Mana
            mana_percent = (mana_current / mana_max * 100) if mana_max > 0 else 0
            self.mana_label.config(text=f"{mana_current}/{mana_max} ({mana_percent:.1f}%)")
            self.mana_progressbar['value'] = mana_percent
            
            # Color coding based on thresholds
            hp_threshold = self.hp_threshold_var.get()
            mana_threshold = self.mana_threshold_var.get()
            
            hp_color = "red" if hp_percent <= hp_threshold else "green"
            mana_color = "red" if mana_percent <= mana_threshold else "blue"
            
            self.hp_label.config(foreground=hp_color)
            self.mana_label.config(foreground=mana_color)
        
        self.root.after(0, update)
    
    def save_hp_settings(self):
        """Save HP settings to configuration"""
        self.bot.config_manager.set_hp_enabled(self.hp_enabled_var.get())
        self.bot.config_manager.set_hp_threshold(self.hp_threshold_var.get())
        self.bot.config_manager.set_hp_key(self.hp_key_var.get())
        self.bot.config_manager.save_config()
    
    def save_mana_settings(self):
        """Save Mana settings to configuration"""
        self.bot.config_manager.set_mana_enabled(self.mana_enabled_var.get())
        self.bot.config_manager.set_mana_threshold(self.mana_threshold_var.get())
        self.bot.config_manager.set_mana_key(self.mana_key_var.get())
        self.bot.config_manager.save_config()
    
    def save_general_settings(self):
        """Save general settings to configuration"""
        self.bot.config_manager.set_scan_interval(self.scan_interval_var.get())
        self.bot.config_manager.save_config()
    
    def log_message(self, message: str):
        """Add message to log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)  # Auto-scroll to bottom
        self.log_text.config(state=tk.DISABLED)
    
    def run(self):
        """Start the GUI main loop"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def on_closing(self):
        """Handle application closing"""
        if self.is_monitoring:
            self.stop_monitoring()
        self.root.destroy()
