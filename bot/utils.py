"""
Utility functions for Windows 11 compatibility
"""

import ctypes
import sys
import os
import subprocess
import platform

def is_admin():
    """Check if the current process has administrator privileges"""
    try:
        if platform.system() == "Windows":
            return ctypes.windll.shell32.IsUserAnAdmin()
        else:
            return False
    except:
        return False

def run_as_admin():
    """Restart the current script with administrator privileges"""
    if is_admin():
        return True
    else:
        try:
            if platform.system() == "Windows":
                # Re-run the program with admin privileges
                ctypes.windll.shell32.ShellExecuteW(
                    None, 
                    "runas", 
                    sys.executable, 
                    " ".join(sys.argv), 
                    None, 
                    1
                )
                return True
            else:
                return False
        except:
            return False

def get_windows_version():
    """Get Windows version information"""
    try:
        import platform
        return platform.platform()
    except:
        return "Unknown"

def is_process_running(process_name: str) -> bool:
    """Check if a process is running"""
    try:
        import psutil
        for proc in psutil.process_iter(['name']):
            if proc.info['name'].lower() == process_name.lower():
                return True
    except:
        pass
    return False

def get_process_list():
    """Get list of running processes"""
    try:
        import psutil
        processes = []
        for proc in psutil.process_iter(['pid', 'name']):
            try:
                processes.append((proc.info['pid'], proc.info['name']))
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        return processes
    except:
        return []

def check_windows11_compatibility():
    """Check Windows 11 specific compatibility"""
    checks = {
        'admin_privileges': is_admin(),
        'windows_version': get_windows_version(),
        'required_modules': True
    }
    
    # Check required modules
    required_modules = ['psutil', 'pynput', 'configparser']
    for module in required_modules:
        try:
            __import__(module)
        except ImportError:
            checks['required_modules'] = False
            break
    
    return checks

def setup_windows11_dpi_awareness():
    """Setup DPI awareness for Windows 11"""
    try:
        if platform.system() == "Windows":
            # Set DPI awareness for better scaling on Windows 11
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except:
        # Fallback for older Windows versions
        try:
            if platform.system() == "Windows":
                ctypes.windll.user32.SetProcessDPIAware()
        except:
            pass

def request_uac_elevation():
    """Request UAC elevation if not already running as admin"""
    if not is_admin():
        print("Administrator privileges required for memory access.")
        print("Please restart the application as administrator.")
        return False
    return True
