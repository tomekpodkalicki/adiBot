"""
Demo version - Tibi Souls of Elysium Bot
Simplified version for demonstration without Windows dependencies
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import time
import random
from datetime import datetime

class DemoBot:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()
        self.create_widgets()
        
        # Demo values
        self.hp_current = 415
        self.hp_max = 415
        self.mana_current = 250
        self.mana_max = 250
        self.monitoring = False
        self.demo_thread = None
        
    def setup_window(self):
        """Configure main window"""
        self.root.title("Tibi Souls of Elysium Bot - DEMO")
        self.root.geometry("600x700")
        self.root.resizable(True, True)
        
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
        title_label = ttk.Label(main_frame, text="Tibi Souls of Elysium Bot - DEMO", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=row, column=0, columnspan=3, pady=(0, 20))
        row += 1
        
        # Demo notice
        demo_label = ttk.Label(main_frame, 
                              text="⚠️ To jest wersja demonstracyjna. Prawdziwa aplikacja działa tylko na Windows!",
                              foreground="red", font=("Arial", 10, "bold"))
        demo_label.grid(row=row, column=0, columnspan=3, pady=(0, 10))
        row += 1
        
        # Status section
        status_frame = ttk.LabelFrame(main_frame, text="Status", padding="10")
        status_frame.grid(row=row, column=0, columnspan=3, sticky="we", pady=(0, 10))
        status_frame.columnconfigure(0, weight=1)
        row += 1
        
        self.status_label = ttk.Label(status_frame, text="Ready to start demo", 
                                     foreground="blue")
        self.status_label.grid(row=0, column=0, sticky="we")
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=row, column=0, columnspan=3, pady=(0, 10))
        row += 1
        
        self.start_button = ttk.Button(button_frame, text="Start Demo", 
                                      command=self.start_demo)
        self.start_button.pack(side=tk.LEFT, padx=(0, 5))
        
        self.stop_button = ttk.Button(button_frame, text="Stop Demo", 
                                     command=self.stop_demo, state="disabled")
        self.stop_button.pack(side=tk.LEFT, padx=(0, 5))
        
        # Values display section
        values_frame = ttk.LabelFrame(main_frame, text="Current Values (DEMO)", padding="10")
        values_frame.grid(row=row, column=0, columnspan=3, sticky="we", pady=(0, 10))
        values_frame.columnconfigure(1, weight=1)
        row += 1
        
        # HP display
        ttk.Label(values_frame, text="HP:").grid(row=0, column=0, sticky=tk.W)
        self.hp_label = ttk.Label(values_frame, text="415/415 (100%)", font=("Arial", 10, "bold"), foreground="green")
        self.hp_label.grid(row=0, column=1, sticky=tk.W, padx=(10, 0))
        
        self.hp_progressbar = ttk.Progressbar(values_frame, length=200, mode='determinate')
        self.hp_progressbar.grid(row=0, column=2, padx=(10, 0))
        self.hp_progressbar['value'] = 100
        
        # Mana display
        ttk.Label(values_frame, text="Mana:").grid(row=1, column=0, sticky=tk.W)
        self.mana_label = ttk.Label(values_frame, text="250/250 (100%)", font=("Arial", 10, "bold"), foreground="blue")
        self.mana_label.grid(row=1, column=1, sticky=tk.W, padx=(10, 0))
        
        self.mana_progressbar = ttk.Progressbar(values_frame, length=200, mode='determinate')
        self.mana_progressbar.grid(row=1, column=2, padx=(10, 0))
        self.mana_progressbar['value'] = 100
        
        # HP Configuration
        hp_frame = ttk.LabelFrame(main_frame, text="HP Settings", padding="10")
        hp_frame.grid(row=row, column=0, columnspan=3, sticky="we", pady=(0, 10))
        hp_frame.columnconfigure(1, weight=1)
        row += 1
        
        self.hp_enabled_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(hp_frame, text="Enable HP monitoring", 
                       variable=self.hp_enabled_var).grid(row=0, column=0, columnspan=3, sticky=tk.W)
        
        ttk.Label(hp_frame, text="Threshold (%):").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        self.hp_threshold_var = tk.DoubleVar(value=50)
        ttk.Spinbox(hp_frame, from_=1, to=99, textvariable=self.hp_threshold_var, width=10).grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=(5, 0))
        
        ttk.Label(hp_frame, text="Healing Key:").grid(row=2, column=0, sticky=tk.W, pady=(5, 0))
        self.hp_key_var = tk.StringVar(value="F1")
        ttk.Entry(hp_frame, textvariable=self.hp_key_var, width=10).grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=(5, 0))
        
        # Mana Configuration
        mana_frame = ttk.LabelFrame(main_frame, text="Mana Settings", padding="10")
        mana_frame.grid(row=row, column=0, columnspan=3, sticky="we", pady=(0, 10))
        mana_frame.columnconfigure(1, weight=1)
        row += 1
        
        self.mana_enabled_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(mana_frame, text="Enable Mana monitoring", 
                       variable=self.mana_enabled_var).grid(row=0, column=0, columnspan=3, sticky=tk.W)
        
        ttk.Label(mana_frame, text="Threshold (%):").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        self.mana_threshold_var = tk.DoubleVar(value=30)
        ttk.Spinbox(mana_frame, from_=1, to=99, textvariable=self.mana_threshold_var, width=10).grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=(5, 0))
        
        ttk.Label(mana_frame, text="Mana Key:").grid(row=2, column=0, sticky=tk.W, pady=(5, 0))
        self.mana_key_var = tk.StringVar(value="F2")
        ttk.Entry(mana_frame, textvariable=self.mana_key_var, width=10).grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=(5, 0))
        
        # Log section
        log_frame = ttk.LabelFrame(main_frame, text="Activity Log", padding="10")
        log_frame.grid(row=row, column=0, columnspan=3, sticky="wens", pady=(0, 10))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(row, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=10, state=tk.DISABLED)
        self.log_text.grid(row=0, column=0, sticky="wens")
        
        # Initial log message
        self.log_message("Demo version ready - pokazuje jak działa interfejs")
        self.log_message("Na Windows: pobierz pliki, uruchom install_windows.bat, następnie python main.py")
    
    def log_message(self, message: str):
        """Add message to log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
    
    def update_values(self):
        """Update HP/Mana display"""
        hp_percent = (self.hp_current / self.hp_max * 100) if self.hp_max > 0 else 0
        mana_percent = (self.mana_current / self.mana_max * 100) if self.mana_max > 0 else 0
        
        self.hp_label.config(text=f"{self.hp_current}/{self.hp_max} ({hp_percent:.1f}%)")
        self.hp_progressbar['value'] = hp_percent
        
        self.mana_label.config(text=f"{self.mana_current}/{self.mana_max} ({mana_percent:.1f}%)")
        self.mana_progressbar['value'] = mana_percent
        
        # Color coding
        hp_threshold = self.hp_threshold_var.get()
        mana_threshold = self.mana_threshold_var.get()
        
        hp_color = "red" if hp_percent <= hp_threshold else "green"
        mana_color = "red" if mana_percent <= mana_threshold else "blue"
        
        self.hp_label.config(foreground=hp_color)
        self.mana_label.config(foreground=mana_color)
    
    def demo_loop(self):
        """Demo simulation loop"""
        while self.monitoring:
            # Simulate HP/Mana changes
            if random.random() < 0.3:  # 30% chance of taking damage
                damage = random.randint(10, 50)
                self.hp_current = max(0, self.hp_current - damage)
                self.log_message(f"Otrzymano {damage} obrażeń - HP: {self.hp_current}")
            
            if random.random() < 0.4:  # 40% chance of using mana
                mana_cost = random.randint(15, 30)
                self.mana_current = max(0, self.mana_current - mana_cost)
                self.log_message(f"Użyto {mana_cost} many - Mana: {self.mana_current}")
            
            # Check thresholds
            hp_percent = (self.hp_current / self.hp_max * 100)
            mana_percent = (self.mana_current / self.mana_max * 100)
            
            if self.hp_enabled_var.get() and hp_percent <= self.hp_threshold_var.get():
                heal_amount = random.randint(80, 120)
                self.hp_current = min(self.hp_max, self.hp_current + heal_amount)
                self.log_message(f"HP niskie ({hp_percent:.1f}%) - Użyto {self.hp_key_var.get()} - Wyleczono {heal_amount} HP")
            
            if self.mana_enabled_var.get() and mana_percent <= self.mana_threshold_var.get():
                mana_restore = random.randint(60, 100)
                self.mana_current = min(self.mana_max, self.mana_current + mana_restore)
                self.log_message(f"Mana niska ({mana_percent:.1f}%) - Użyto {self.mana_key_var.get()} - Przywrócono {mana_restore} many")
            
            # Natural regeneration
            if self.hp_current < self.hp_max and random.random() < 0.1:
                self.hp_current = min(self.hp_max, self.hp_current + random.randint(1, 5))
            
            if self.mana_current < self.mana_max and random.random() < 0.1:
                self.mana_current = min(self.mana_max, self.mana_current + random.randint(1, 3))
            
            # Update GUI
            self.root.after(0, self.update_values)
            
            time.sleep(1)  # 1 second intervals for demo
    
    def start_demo(self):
        """Start demo monitoring"""
        if not self.monitoring:
            self.monitoring = True
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            self.status_label.config(text="Demo monitoring started", foreground="green")
            
            self.demo_thread = threading.Thread(target=self.demo_loop, daemon=True)
            self.demo_thread.start()
            
            self.log_message("Demo monitoring started - obserwuj symulację HP/MP")
    
    def stop_demo(self):
        """Stop demo monitoring"""
        self.monitoring = False
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        self.status_label.config(text="Demo monitoring stopped", foreground="red")
        self.log_message("Demo monitoring stopped")
    
    def run(self):
        """Start the GUI main loop"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def on_closing(self):
        """Handle application closing"""
        if self.monitoring:
            self.stop_demo()
        self.root.destroy()

if __name__ == "__main__":
    demo = DemoBot()
    demo.run()