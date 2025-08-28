"""
OTClient Memory Reader - Professional approach
Based on research from TibiaBotNG and professional bot techniques
"""

import ctypes
import ctypes.wintypes
import struct
import platform
from typing import Optional, Tuple

# Windows API constants
PROCESS_QUERY_INFORMATION = 0x0400
PROCESS_VM_READ = 0x0010

class OTClientMemoryReader:
    def __init__(self, process_id: int):
        self.process_id = process_id
        self.process_handle = None
        self.base_address = None
        self.g_game_pointer = None
        self.localplayer_offset = None
        
        if platform.system() == "Windows":
            self.open_process()
            self._find_base_address()
            self._find_g_game_pointer()
        
    def open_process(self):
        """Open process handle with required permissions"""
        if platform.system() == "Windows":
            kernel32 = ctypes.windll.kernel32
            self.process_handle = kernel32.OpenProcess(
                PROCESS_QUERY_INFORMATION | PROCESS_VM_READ,
                False,
                self.process_id
            )
            
    def close_process(self):
        """Close process handle"""
        if self.process_handle and platform.system() == "Windows":
            kernel32 = ctypes.windll.kernel32
            kernel32.CloseHandle(self.process_handle)
            self.process_handle = None
    
    def read_memory(self, address: int, size: int) -> bytes:
        """Read memory from specified address"""
        if not self.process_handle or platform.system() != "Windows":
            return b""
        
        buffer = ctypes.create_string_buffer(size)
        bytes_read = ctypes.c_size_t()
        
        kernel32 = ctypes.windll.kernel32
        result = kernel32.ReadProcessMemory(
            self.process_handle,
            ctypes.c_void_p(address),
            buffer,
            size,
            ctypes.byref(bytes_read)
        )
        
        if not result:
            return b""
        
        return buffer.raw[:bytes_read.value]
    
    def read_int32(self, address: int) -> Optional[int]:
        """Read 32-bit integer from memory"""
        data = self.read_memory(address, 4)
        if len(data) == 4:
            return struct.unpack('<I', data)[0]
        return None
    
    def read_pointer(self, address: int) -> Optional[int]:
        """Read pointer (32 or 64-bit depending on process)"""
        # For OTClient, usually 32-bit even on 64-bit systems
        pointer_size = 4  # 32-bit pointer
        data = self.read_memory(address, pointer_size)
        if len(data) == pointer_size:
            return struct.unpack('<I', data)[0]
        return None
    
    def _find_base_address(self):
        """Find OTClient base address using Windows API"""
        if platform.system() != "Windows":
            return
            
        try:
            # Get module information for the main executable
            kernel32 = ctypes.windll.kernel32
            psapi = ctypes.windll.psapi
            
            # Get list of modules
            module_handles = (ctypes.wintypes.HMODULE * 1024)()
            cb_needed = ctypes.wintypes.DWORD()
            
            result = psapi.EnumProcessModules(
                self.process_handle,
                ctypes.byref(module_handles),
                ctypes.sizeof(module_handles),
                ctypes.byref(cb_needed)
            )
            
            if result:
                # First module is usually the main executable
                self.base_address = module_handles[0]
                print(f"[DEBUG] OTClient base address: 0x{self.base_address:08x}")
                
        except Exception as e:
            print(f"[DEBUG] Error finding base address: {e}")
    
    def _find_g_game_pointer(self):
        """Find g_game global pointer in OTClient"""
        if not self.base_address:
            return
            
        print("[DEBUG] Searching for g_game pointer...")
        
        # Common offsets where g_game might be located relative to base
        # These are typical patterns found in OTClient
        possible_offsets = [
            0x100000, 0x200000, 0x300000, 0x400000,  # Common data sections
            0x50000, 0x60000, 0x70000, 0x80000, 0x90000,  # Smaller offsets
            0x10000, 0x20000, 0x30000, 0x40000         # Very close to base
        ]
        
        for offset in possible_offsets:
            try:
                candidate_address = self.base_address + offset
                
                # Search in this region for g_game pointer
                region_size = 0x10000  # 64KB search region
                for i in range(0, region_size, 4):  # 4-byte alignment
                    test_address = candidate_address + i
                    
                    # Read potential pointer
                    pointer_value = self.read_pointer(test_address)
                    if pointer_value and self._validate_g_game_pointer(pointer_value):
                        self.g_game_pointer = test_address
                        print(f"[DEBUG] Found g_game pointer at: 0x{test_address:08x} -> 0x{pointer_value:08x}")
                        return
                        
            except Exception:
                continue
        
        print("[DEBUG] g_game pointer not found with standard method, trying signature scan...")
        self._signature_scan_g_game()
    
    def _validate_g_game_pointer(self, game_object_address: int) -> bool:
        """Validate if this could be g_game by checking object structure"""
        try:
            # Try to read what should be LocalPlayer pointer (typically at offset 0x4 or 0x8)
            for player_offset in [0x4, 0x8, 0xC, 0x10]:
                localplayer_ptr = self.read_pointer(game_object_address + player_offset)
                if localplayer_ptr and self._validate_localplayer(localplayer_ptr):
                    self.localplayer_offset = player_offset
                    return True
            return False
        except:
            return False
    
    def _validate_localplayer(self, player_address: int) -> bool:
        """Validate if this could be LocalPlayer by checking for reasonable HP/Mana values"""
        try:
            # Common offsets for HP/Mana in player objects
            hp_offsets = [0x10, 0x14, 0x18, 0x1C, 0x20, 0x24, 0x28, 0x2C, 0x30, 0x34]
            
            for offset in hp_offsets:
                hp = self.read_int32(player_address + offset)
                max_hp = self.read_int32(player_address + offset + 4)
                
                # Check if these look like reasonable HP values
                if (hp and max_hp and 
                    50 <= max_hp <= 5000 and 
                    0 <= hp <= max_hp and
                    hp > 0):
                    return True
            return False
        except:
            return False
    
    def _signature_scan_g_game(self):
        """Scan for g_game using byte patterns (more advanced technique)"""
        # This would implement signature scanning for specific byte patterns
        # that identify g_game initialization or usage in OTClient
        print("[DEBUG] Signature scanning not yet implemented")
        pass
    
    def get_hp_mana(self) -> Tuple[int, int, int, int]:
        """Get current HP/Mana values from g_game -> LocalPlayer"""
        if not self.g_game_pointer or not self.localplayer_offset:
            return 0, 0, 0, 0
        
        try:
            # Read g_game pointer
            game_object = self.read_pointer(self.g_game_pointer)
            if not game_object:
                return 0, 0, 0, 0
            
            # Read LocalPlayer pointer
            localplayer = self.read_pointer(game_object + self.localplayer_offset)
            if not localplayer:
                return 0, 0, 0, 0
            
            # Try different offset combinations for HP/Mana
            hp_offsets = [0x10, 0x14, 0x18, 0x1C, 0x20, 0x24, 0x28, 0x2C]
            
            for hp_offset in hp_offsets:
                hp = self.read_int32(localplayer + hp_offset)
                max_hp = self.read_int32(localplayer + hp_offset + 4)
                mana = self.read_int32(localplayer + hp_offset + 8)
                max_mana = self.read_int32(localplayer + hp_offset + 12)
                
                # Validate values
                if (hp and max_hp and mana and max_mana and
                    50 <= max_hp <= 5000 and 0 <= hp <= max_hp and
                    30 <= max_mana <= 2000 and 0 <= mana <= max_mana):
                    
                    print(f"[DEBUG] Found HP/Mana at offset 0x{hp_offset:02x}: {hp}/{max_hp}, {mana}/{max_mana}")
                    return hp, max_hp, mana, max_mana
            
            return 0, 0, 0, 0
            
        except Exception as e:
            print(f"[DEBUG] Error reading HP/Mana: {e}")
            return 0, 0, 0, 0
    
    def __del__(self):
        """Cleanup when object is destroyed"""
        self.close_process()