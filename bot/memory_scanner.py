"""
Memory Scanner for Windows 11
Handles process memory scanning and pattern recognition
"""

import ctypes
import ctypes.wintypes
import struct
import re
import platform
from typing import List, Tuple, Optional

# Windows API constants
PROCESS_QUERY_INFORMATION = 0x0400
PROCESS_VM_READ = 0x0010
PROCESS_VM_WRITE = 0x0020
PROCESS_VM_OPERATION = 0x0008
MEM_COMMIT = 0x1000
PAGE_READONLY = 0x02
PAGE_READWRITE = 0x04
PAGE_EXECUTE_READ = 0x20
PAGE_EXECUTE_READWRITE = 0x40

class MEMORY_BASIC_INFORMATION(ctypes.Structure):
    _fields_ = [
        ("BaseAddress", ctypes.c_void_p),
        ("AllocationBase", ctypes.c_void_p),
        ("AllocationProtect", ctypes.wintypes.DWORD),
        ("RegionSize", ctypes.c_size_t),
        ("State", ctypes.wintypes.DWORD),
        ("Protect", ctypes.wintypes.DWORD),
        ("Type", ctypes.wintypes.DWORD),
    ]

class MemoryScanner:
    def __init__(self, process_id: int):
        self.process_id = process_id
        self.process_handle = None
        self.open_process()
    
    def open_process(self):
        """Open process handle with required permissions"""
        try:
            if platform.system() == "Windows":
                kernel32 = ctypes.windll.kernel32
                self.process_handle = kernel32.OpenProcess(
                    PROCESS_QUERY_INFORMATION | PROCESS_VM_READ | PROCESS_VM_OPERATION,
                    False,
                    self.process_id
                )
                if not self.process_handle:
                    raise Exception(f"Failed to open process {self.process_id}")
            else:
                raise Exception("This application is designed for Windows only")
        except Exception as e:
            raise Exception(f"Error opening process: {str(e)}")
    
    def close_process(self):
        """Close process handle"""
        if self.process_handle and platform.system() == "Windows":
            kernel32 = ctypes.windll.kernel32
            kernel32.CloseHandle(self.process_handle)
            self.process_handle = None
    
    def read_memory(self, address: int, size: int) -> bytes:
        """Read memory from specified address"""
        if not self.process_handle:
            raise Exception("Process handle not available")
        
        buffer = ctypes.create_string_buffer(size)
        bytes_read = ctypes.c_size_t()
        
        if platform.system() == "Windows":
            kernel32 = ctypes.windll.kernel32
            result = kernel32.ReadProcessMemory(
                self.process_handle,
                ctypes.c_void_p(address),
                buffer,
                size,
                ctypes.byref(bytes_read)
            )
        else:
            result = False
        
        if not result:
            return b""
        
        return buffer.raw[:bytes_read.value]
    
    def scan_memory_regions(self) -> List[Tuple[int, int]]:
        """Get list of readable memory regions"""
        regions = []
        address = 0
        max_address = 0x7FFFFFFFFFFFFFFF  # Max user space address on x64
        
        while address < max_address:
            mbi = MEMORY_BASIC_INFORMATION()
            if platform.system() == "Windows":
                kernel32 = ctypes.windll.kernel32
                result = kernel32.VirtualQueryEx(
                    self.process_handle,
                    ctypes.c_void_p(address),
                    ctypes.byref(mbi),
                    ctypes.sizeof(mbi)
                )
            else:
                result = 0
            
            if not result:
                break
            
            # Check if region is committed and readable
            if (mbi.State == MEM_COMMIT and mbi.BaseAddress and mbi.RegionSize and
                mbi.Protect in [PAGE_READONLY, PAGE_READWRITE, 
                               PAGE_EXECUTE_READ, PAGE_EXECUTE_READWRITE]):
                regions.append((mbi.BaseAddress, mbi.RegionSize))
            
            if mbi.BaseAddress and mbi.RegionSize:
                address = mbi.BaseAddress + mbi.RegionSize
            else:
                break
        
        return regions
    
    def search_pattern(self, pattern: bytes, regions: Optional[List[Tuple[int, int]]] = None) -> List[int]:
        """Search for byte pattern in memory"""
        if regions is None:
            regions = self.scan_memory_regions()
        
        matches = []
        
        for base_addr, size in regions:
            try:
                # Ensure we have valid values
                if not base_addr or not size or size <= 0:
                    continue
                    
                # Read memory in chunks to avoid large allocations
                chunk_size = min(size, 0x100000)  # 1MB chunks
                offset = 0
                
                while offset < size:
                    current_chunk_size = min(chunk_size, size - offset)
                    memory_data = self.read_memory(base_addr + offset, current_chunk_size)
                    
                    if len(memory_data) < len(pattern):
                        offset += current_chunk_size
                        continue
                    
                    # Search for pattern in this chunk
                    start_pos = 0
                    while True:
                        pos = memory_data.find(pattern, start_pos)
                        if pos == -1:
                            break
                        
                        matches.append(base_addr + offset + pos)
                        start_pos = pos + 1
                    
                    offset += current_chunk_size
                    
            except Exception as e:
                # Skip regions that can't be read
                continue
        
        return matches
    
    def search_hp_mana_pattern(self) -> List[Tuple[int, str]]:
        """Search for HP/Mana value patterns like '415/415'"""
        matches = []
        
        try:
            regions = self.scan_memory_regions()
            if not regions:
                return matches
        except Exception as e:
            return matches
        
        # Multiple patterns for different game clients
        patterns = [
            re.compile(rb'\d{1,4}/\d{1,4}'),           # Standard: "415/415"
            re.compile(rb'\d{1,4}\x00\x00\x00/\d{1,4}'), # With null bytes
            re.compile(rb'HP:\s*\d{1,4}/\d{1,4}'),     # With HP label
            re.compile(rb'MP:\s*\d{1,4}/\d{1,4}'),     # With MP label
            re.compile(rb'Health:\s*\d{1,4}/\d{1,4}'), # With Health label
            re.compile(rb'Mana:\s*\d{1,4}/\d{1,4}'),   # With Mana label
            re.compile(rb'\d{1,4}\x20/\x20\d{1,4}'),   # With spaces
            re.compile(rb'\d{1,4}\x2F\d{1,4}'),        # Direct slash
        ]
        
        for base_addr, size in regions:
            try:
                # Ensure we have valid values
                if not base_addr or not size or size <= 0:
                    continue
                    
                # Read memory in smaller chunks for text search
                chunk_size = min(size, 0x10000)  # 64KB chunks
                offset = 0
                
                while offset < size:
                    current_chunk_size = min(chunk_size, size - offset)
                    memory_data = self.read_memory(base_addr + offset, current_chunk_size)
                    
                    if len(memory_data) == 0:
                        offset += current_chunk_size
                        continue
                    
                    # Search for HP/Mana patterns using multiple patterns
                    for pattern in patterns:
                        for match in pattern.finditer(memory_data):
                            address = base_addr + offset + match.start()
                            value = match.group(0).decode('ascii', errors='ignore')
                            # Clean up the value (remove labels, extra spaces)
                            clean_value = re.sub(r'[^0-9/]', '', value)
                            if '/' in clean_value and len(clean_value.split('/')) == 2:
                                matches.append((address, clean_value))
                    
                    offset += current_chunk_size
                    
            except Exception as e:
                continue
        
        # Also search for integer values that might be HP/Mana
        matches.extend(self._search_integer_hp_mana_patterns(regions))
        
        return matches
    
    def _search_integer_hp_mana_patterns(self, regions: List[Tuple[int, int]]) -> List[Tuple[int, str]]:
        """Search for HP/Mana stored as separate integer values"""
        matches = []
        
        for base_addr, size in regions:
            try:
                if not base_addr or not size or size <= 0:
                    continue
                    
                # Read memory in smaller chunks
                chunk_size = min(size, 0x1000)  # 4KB chunks
                offset = 0
                
                while offset < size:
                    current_chunk_size = min(chunk_size, size - offset)
                    memory_data = self.read_memory(base_addr + offset, current_chunk_size)
                    
                    if len(memory_data) < 8:  # Need at least 8 bytes for two integers
                        offset += current_chunk_size
                        continue
                    
                    # Search for potential HP/Mana integer pairs
                    for i in range(0, len(memory_data) - 7, 4):  # Step by 4 bytes (int32)
                        try:
                            # Read two consecutive 32-bit integers
                            current = struct.unpack('<I', memory_data[i:i+4])[0]
                            maximum = struct.unpack('<I', memory_data[i+4:i+8])[0]
                            
                            # Filter realistic HP/Mana values
                            if (50 <= maximum <= 2000 and 0 <= current <= maximum and 
                                current > 0 and maximum > current):
                                
                                address = base_addr + offset + i
                                value = f"{current}/{maximum}"
                                matches.append((address, value))
                                
                        except (struct.error, OverflowError):
                            continue
                    
                    offset += current_chunk_size
                    
            except Exception:
                continue
                
        return matches
    
    def read_int32(self, address: int) -> Optional[int]:
        """Read 32-bit integer from memory address"""
        try:
            data = self.read_memory(address, 4)
            if len(data) == 4:
                return struct.unpack('<I', data)[0]
        except:
            pass
        return None
    
    def read_string(self, address: int, max_length: int = 256) -> Optional[str]:
        """Read null-terminated string from memory address"""
        try:
            data = self.read_memory(address, max_length)
            if data:
                # Find null terminator
                null_pos = data.find(b'\x00')
                if null_pos != -1:
                    data = data[:null_pos]
                return data.decode('ascii', errors='ignore')
        except:
            pass
        return None

    def __del__(self):
        """Cleanup when object is destroyed"""
        self.close_process()
