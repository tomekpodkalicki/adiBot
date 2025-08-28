"""
Game Monitor - Core monitoring logic for HP/Mana values
"""

import time
import threading
import psutil
import re
from typing import Optional, Tuple, Dict, List
try:
    import platform
    if platform.system() == "Windows":
        from memory_scanner import MemoryScanner
        from key_simulator import KeySimulator
        from otclient_memory_reader import OTClientMemoryReader
    else:
        from memory_scanner_linux import MemoryScanner
        from key_simulator_linux import KeySimulator
        OTClientMemoryReader = None
except ImportError:
    from memory_scanner_linux import MemoryScanner  
    from key_simulator_linux import KeySimulator
    OTClientMemoryReader = None
from config_manager import ConfigManager

class GameMonitor:
    def __init__(self, config_manager: ConfigManager):
        self.config = config_manager
        self.memory_scanner = None
        self.otclient_reader = None
        self.key_simulator = KeySimulator()
        self.process_name = "client.exe"  # Common Tibia client name
        self.process_id = None
        self.running = False
        self.monitoring_thread = None
        
        # HP/Mana tracking
        self.current_hp = 0
        self.max_hp = 0
        self.current_mana = 0
        self.max_mana = 0
        self.hp_addresses = []
        self.mana_addresses = []
        
        # Callbacks for GUI updates
        self.status_callback = None
        self.values_callback = None
        
    def set_callbacks(self, status_callback=None, values_callback=None):
        """Set callback functions for GUI updates"""
        self.status_callback = status_callback
        self.values_callback = values_callback
    
    def find_game_process(self) -> Optional[int]:
        """Find the game process by name"""
        possible_names = [
            "client.exe", 
            "tibia.exe", 
            "tibiaclient.exe",
            "souls.exe",
            "elysium.exe",
            "tibiasouls.exe",
            "soulsofelysium.exe",
            "game.exe",
            "launcher.exe",
            "main.exe",
            "otclient",  # OTClient (Open Tibia Client)
            self.process_name  # Custom process name from config
        ]
        
        found_processes = []
        
        for proc in psutil.process_iter(['pid', 'name']):
            try:
                proc_name = proc.info['name'].lower()
                found_processes.append((proc.info['pid'], proc.info['name']))
                
                for name in possible_names:
                    if name and name.lower() in proc_name:
                        self._update_status(f"Found game process: {proc.info['name']} (PID: {proc.info['pid']})")
                        self.process_name = proc.info['name']  # Store actual process name
                        return proc.info['pid']
                
                # Special check for OTClient with random numbers
                if 'otclient' in proc_name and '.exe' in proc_name:
                    self._update_status(f"Found OTClient game process: {proc.info['name']} (PID: {proc.info['pid']})")
                    self.process_name = proc.info['name']  # Store actual process name
                    return proc.info['pid']
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        # Debug: Show all processes for troubleshooting
        self._show_all_processes(found_processes)
        return None
    
    def _show_all_processes(self, processes):
        """Show all running processes for debugging"""
        self._update_status("=== DEBUG: Lista wszystkich procesów (szukaj nazwy Tibii) ===")
        
        # Filter and show potential game processes
        game_related = []
        for pid, name in processes:
            name_lower = name.lower()
            if any(keyword in name_lower for keyword in ['tibia', 'souls', 'elysium', 'game', 'client']):
                game_related.append((pid, name))
        
        if game_related:
            self._update_status("Znalezione procesy które mogą być grą:")
            for pid, name in game_related[:10]:  # Show first 10
                self._update_status(f"  - {name} (PID: {pid})")
        else:
            self._update_status("Nie znaleziono procesów zawierających 'tibia', 'souls', 'elysium'")
            self._update_status("Pierwsze 20 procesów (.exe):")
            exe_processes = [(p, n) for p, n in processes if n.endswith('.exe')][:20]
            for pid, name in exe_processes:
                self._update_status(f"  - {name} (PID: {pid})")
        
        self._update_status("=== Skopiuj dokładną nazwę procesu i wklej w config.ini ===")
    
    def set_custom_process_name(self, process_name: str):
        """Set custom process name for the game"""
        self.process_name = process_name
        self.config.set_process_name(process_name)
        self.config.save_config()
        self._update_status(f"Ustawiono proces gry na: {process_name}")
    
    def attach_to_process(self) -> bool:
        """Attach to the game process"""
        try:
            self.process_id = self.find_game_process()
            if not self.process_id:
                self._update_status("Game process not found")
                return False
            
            # Initialize memory scanner
            if self.memory_scanner:
                self.memory_scanner.close_process()
            
            self.memory_scanner = MemoryScanner(self.process_id)
            self._update_status(f"Attached to process ID: {self.process_id}")
            
            # Try to find HP/Mana memory addresses
            # For OTClient, use professional memory reader
            if 'otclient' in self.get_process_name().lower() and OTClientMemoryReader:
                self._setup_otclient_reader()
            else:
                self._find_hp_mana_addresses()
            
            return True
            
        except Exception as e:
            self._update_status(f"Failed to attach to process: {str(e)}")
            return False
    
    def _find_hp_mana_addresses(self):
        """Search for HP/Mana value addresses in memory"""
        if not self.memory_scanner:
            return
        
        try:
            self._update_status("Searching for HP/Mana patterns...")
            
            # Search for HP/Mana patterns in memory
            patterns = self.memory_scanner.search_hp_mana_pattern()
            
            # Filter and categorize potential HP/Mana addresses
            self.hp_addresses = []
            self.mana_addresses = []
            
            self._update_status(f"Found {len(patterns)} total patterns, analyzing...")
            
            for address, value in patterns:
                if '/' in value:
                    try:
                        current, maximum = map(int, value.split('/'))
                        
                        # More flexible heuristics for OTClient
                        if current <= maximum and maximum > 0 and current >= 0:
                            # HP values typically 100+ and higher than mana
                            if maximum >= 100:  # Likely HP
                                self.hp_addresses.append((address, current, maximum))
                            # Mana values typically lower
                            elif maximum >= 30 and maximum < 400:  # Likely Mana
                                self.mana_addresses.append((address, current, maximum))
                                
                        self._update_status(f"Pattern: {value} at 0x{address:08x} -> {'HP' if maximum >= 100 else 'Mana' if maximum >= 30 else 'Unknown'}")
                                
                    except ValueError:
                        continue
            
            # If we didn't find clear HP/Mana distinction, be more flexible
            if len(self.hp_addresses) == 0 and len(self.mana_addresses) == 0 and patterns:
                self._update_status("No clear HP/Mana patterns found, trying flexible matching...")
                for address, value in patterns[:10]:  # Try first 10 patterns
                    if '/' in value:
                        try:
                            current, maximum = map(int, value.split('/'))
                            if 30 <= maximum <= 2000 and 0 <= current <= maximum:
                                # Assume first pattern is HP, second is Mana
                                if len(self.hp_addresses) == 0:
                                    self.hp_addresses.append((address, current, maximum))
                                    self._update_status(f"Assuming HP: {value} at 0x{address:08x}")
                                elif len(self.mana_addresses) == 0:
                                    self.mana_addresses.append((address, current, maximum))
                                    self._update_status(f"Assuming Mana: {value} at 0x{address:08x}")
                        except ValueError:
                            continue
            
            # Sort by address to get consistent ordering
            self.hp_addresses.sort(key=lambda x: x[0])
            self.mana_addresses.sort(key=lambda x: x[0])
            
            status_msg = f"Found {len(self.hp_addresses)} HP and {len(self.mana_addresses)} Mana patterns"
            self._update_status(status_msg)
            
            if len(self.hp_addresses) == 0 and len(self.mana_addresses) == 0:
                self._update_status("No HP/Mana patterns found. OTClient may use different memory structure.")
                self._update_status("Starting dynamic detection... Use HP/Mana potions to help bot learn!")
                # Start monitoring memory changes to detect HP/Mana locations
                self._start_dynamic_detection()
            
        except Exception as e:
            self._update_status(f"Error searching for patterns: {str(e)}")
    
    def _start_dynamic_detection(self):
        """Start dynamic detection by monitoring memory changes"""
        self._update_status("Dynamic detection active - use HP/Mana potions or take damage!")
        self.dynamic_detection_active = True
        self.memory_snapshots = []
    
    def _setup_otclient_reader(self):
        """Setup professional OTClient memory reader"""
        try:
            self._update_status("Setting up OTClient professional memory reader...")
            self.otclient_reader = OTClientMemoryReader(self.process_id)
            
            # Test if we can read HP/Mana
            hp, max_hp, mana, max_mana = self.otclient_reader.get_hp_mana()
            if hp > 0 or max_hp > 0 or mana > 0 or max_mana > 0:
                self._update_status(f"OTClient reader working! HP: {hp}/{max_hp}, Mana: {mana}/{max_mana}")
                self.current_hp = hp
                self.max_hp = max_hp
                self.current_mana = mana
                self.max_mana = max_mana
            else:
                self._update_status("OTClient reader attached but no HP/Mana found yet...")
                
        except Exception as e:
            self._update_status(f"Error setting up OTClient reader: {str(e)}")
            # Fallback to standard memory scanner
            self._find_hp_mana_addresses()
    
    def get_process_name(self) -> str:
        """Get current process name"""
        return self.process_name
    
    def _read_hp_mana_values(self) -> Tuple[int, int, int, int]:
        """Read current HP/Mana values from memory"""
        hp_current, hp_max = 0, 0
        mana_current, mana_max = 0, 0
        
        # Use OTClient reader if available
        if self.otclient_reader:
            try:
                hp_current, hp_max, mana_current, mana_max = self.otclient_reader.get_hp_mana()
                return hp_current, hp_max, mana_current, mana_max
            except Exception:
                pass  # Fallback to memory scanner
        
        if not self.memory_scanner:
            return hp_current, hp_max, mana_current, mana_max
        
        try:
            # Try to read HP values
            for address, _, _ in self.hp_addresses[:3]:  # Check first 3 potential addresses
                value_str = self.memory_scanner.read_string(address, 20)
                if value_str and '/' in value_str:
                    try:
                        current, maximum = map(int, value_str.split('/'))
                        if current <= maximum and maximum > hp_max:
                            hp_current, hp_max = current, maximum
                    except ValueError:
                        continue
            
            # Try to read Mana values
            for address, _, _ in self.mana_addresses[:3]:  # Check first 3 potential addresses
                value_str = self.memory_scanner.read_string(address, 20)
                if value_str and '/' in value_str:
                    try:
                        current, maximum = map(int, value_str.split('/'))
                        if current <= maximum and maximum > mana_max:
                            mana_current, mana_max = current, maximum
                    except ValueError:
                        continue
                        
        except Exception as e:
            pass  # Silent fail, will retry next iteration
        
        return hp_current, hp_max, mana_current, mana_max
    
    def _check_thresholds_and_act(self):
        """Check HP/Mana thresholds and trigger actions"""
        if self.max_hp == 0 and self.max_mana == 0:
            return
        
        # Calculate percentages
        hp_percent = (self.current_hp / self.max_hp * 100) if self.max_hp > 0 else 100
        mana_percent = (self.current_mana / self.max_mana * 100) if self.max_mana > 0 else 100
        
        # Check HP threshold
        hp_threshold = self.config.get_hp_threshold()
        hp_key = self.config.get_hp_key()
        if hp_percent <= hp_threshold and hp_key:
            if self.config.is_hp_enabled():
                self.key_simulator.send_key(hp_key)
                self._update_status(f"HP low ({hp_percent:.1f}%) - Pressed {hp_key}")
        
        # Check Mana threshold
        mana_threshold = self.config.get_mana_threshold()
        mana_key = self.config.get_mana_key()
        if mana_percent <= mana_threshold and mana_key:
            if self.config.is_mana_enabled():
                self.key_simulator.send_key(mana_key)
                self._update_status(f"Mana low ({mana_percent:.1f}%) - Pressed {mana_key}")
    
    def _monitoring_loop(self):
        """Main monitoring loop"""
        scan_interval = self.config.get_scan_interval()
        last_successful_read = time.time()
        reconnect_interval = 10  # Try to reconnect every 10 seconds
        
        while self.running:
            try:
                # Check if we need to reconnect to process
                if not self.memory_scanner or time.time() - last_successful_read > reconnect_interval:
                    if not self.attach_to_process():
                        time.sleep(2)
                        continue
                
                # Read HP/Mana values
                hp_current, hp_max, mana_current, mana_max = self._read_hp_mana_values()
                
                # Update values if we got valid readings
                if hp_max > 0 or mana_max > 0:
                    self.current_hp = hp_current
                    self.max_hp = hp_max
                    self.current_mana = mana_current
                    self.max_mana = mana_max
                    last_successful_read = time.time()
                    
                    # Update GUI with current values
                    if self.values_callback:
                        self.values_callback(hp_current, hp_max, mana_current, mana_max)
                    
                    # Check thresholds and act
                    self._check_thresholds_and_act()
                else:
                    # No valid readings, might need to rescan for addresses
                    if time.time() - last_successful_read > 30:  # 30 seconds without valid data
                        self._update_status("No valid HP/Mana data found, rescanning...")
                        self._find_hp_mana_addresses()
                        last_successful_read = time.time()
                
                time.sleep(scan_interval)
                
            except Exception as e:
                self._update_status(f"Monitoring error: {str(e)}")
                time.sleep(2)
    
    def start_monitoring(self):
        """Start the monitoring thread"""
        if self.running:
            return
        
        self.running = True
        self.monitoring_thread = threading.Thread(target=self._monitoring_loop, daemon=True)
        self.monitoring_thread.start()
        self._update_status("Monitoring started")
    
    def stop_monitoring(self):
        """Stop the monitoring thread"""
        self.running = False
        if self.monitoring_thread:
            self.monitoring_thread.join(timeout=2)
        
        if self.memory_scanner:
            self.memory_scanner.close_process()
            self.memory_scanner = None
        
        self._update_status("Monitoring stopped")
    
    def _update_status(self, message: str):
        """Update status through callback"""
        if self.status_callback:
            self.status_callback(message)
    
    def get_current_values(self) -> Dict:
        """Get current HP/Mana values for GUI"""
        return {
            'hp_current': self.current_hp,
            'hp_max': self.max_hp,
            'mana_current': self.current_mana,
            'mana_max': self.max_mana,
            'hp_percent': (self.current_hp / self.max_hp * 100) if self.max_hp > 0 else 0,
            'mana_percent': (self.current_mana / self.max_mana * 100) if self.max_mana > 0 else 0
        }
