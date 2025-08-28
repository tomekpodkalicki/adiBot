# 🎮 Tibia HP/MP Bot - Souls of Elysium

**Windows 11 compatible bot for monitoring HP and Mana in Tibia Souls of Elysium**

## ⚡ QUICK START

1. **Download all files** to folder (e.g., `C:\TibiBot\`)
2. **Run as Administrator:** `install_windows.bat`
3. **Run as Administrator:** `python main.py`
4. **Start your Tibia Souls of Elysium** game
5. **Click "Attach to Game"** in bot
6. **Click "Start Monitoring"**

## 🎯 FEATURES

- **Memory-based monitoring** - Works when game is minimized
- **Auto-detects OTClient** - Finds `otclient_gl-*.exe` automatically  
- **Configurable thresholds** - Set HP/Mana % triggers
- **Function key automation** - Press F1-F12 automatically
- **Real-time logging** - See all bot activity
- **Process debugging** - Shows all running processes to help find your game

## 🔧 SUPPORTED GAME CLIENTS

✅ **OTClient** (`otclient_gl-*.exe`) - **DETECTED AUTOMATICALLY**
✅ **Standard clients** (`client.exe`, `tibia.exe`)
✅ **Custom clients** - Set manually via "Set Process Name"

## ⚙️ CONFIGURATION

### Default Settings:
- **HP Threshold:** 50% → Press F1
- **Mana Threshold:** 30% → Press F2
- **Scan Interval:** 0.5 seconds

### How to Change:
1. Adjust sliders in GUI, or
2. Edit `config.ini` file directly

## 🚨 TROUBLESHOOTING

### "Game process not found"
1. **Check game is running**
2. **Click "Attach to Game"** - bot shows process list in logs
3. **Look for your game** in the log list
4. **If found:** Bot should connect automatically
5. **If not found:** Click "Set Process Name" and enter exact name

### Common Process Names:
- `otclient_gl-1234567890.exe` (OTClient - auto-detected)
- `TibiaClient.exe`
- `client.exe`
- `tibia.exe`

### Permission Errors:
- **Always run as Administrator**
- **Temporarily disable antivirus**
- **Check Windows Defender exclusions**

## 📋 REQUIREMENTS

- **Windows 10/11**
- **Python 3.11+** 
- **Administrator privileges**
- **Libraries:** `psutil`, `pynput` (auto-installed)

## ⚖️ LEGAL NOTICE

- **Use ONLY on private servers where bots are allowed**
- **DO NOT use on official Tibia servers (risk of ban)**
- **Check server rules before using**
- **Author not responsible for consequences**

## 📁 FILES

- `main.py` - Main application
- `gui.py` - User interface
- `game_monitor.py` - HP/Mana monitoring
- `memory_scanner.py` - Memory reading
- `key_simulator.py` - Keyboard automation
- `config_manager.py` - Settings management
- `install_windows.bat` - Dependencies installer
- `config.ini` - Configuration file

## 🆘 SUPPORT

1. **Read:** `INSTRUKCJE_WINDOWS.md` (Polish instructions)
2. **Quick fix:** `SZYBKIE_ROZWIAZANIE.md` (Common problems)
3. **Check logs** in bot interface for detailed errors

---

**🎉 Ready to heal automatically in Tibia Souls of Elysium!**