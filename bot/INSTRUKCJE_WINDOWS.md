# 🎮 INSTRUKCJE INSTALACJI NA WINDOWS 11

## ⚠️ WAŻNE - PRZECZYTAJ PRZED INSTALACJĄ

Ta aplikacja została stworzona **TYLKO DLA WINDOWS 11/10**. Replit używa Linuxa, więc tutaj możesz tylko zobaczyć demo interfejsu.

## 📥 KROK 1: POBIERANIE PLIKÓW

1. **Pobierz wszystkie pliki** z tego projektu do folderu na Windows (np. `C:\TibiBot\`)
2. **Potrzebne pliki główne:**
   - `main.py` - główny plik aplikacji
   - `gui.py` - interfejs graficzny  
   - `game_monitor.py` - monitorowanie gry
   - `memory_scanner.py` - skanowanie pamięci
   - `key_simulator.py` - symulacja klawiszy
   - `config_manager.py` - konfiguracja
   - `utils.py` - funkcje pomocnicze
   - `install_windows.bat` - instalator bibliotek
   - `config.ini` - ustawienia

## 🔧 KROK 2: INSTALACJA PYTHONA

**Jeśli nie masz Pythona:**
1. Idź na https://python.org/downloads/
2. Pobierz Python 3.11 lub nowszy
3. **WAŻNE:** Podczas instalacji zaznacz "Add Python to PATH"

## 📦 KROK 3: INSTALACJA BIBLIOTEK

**Opcja A - Automatyczna (ZALECANA):**
1. Otwórz folder z botam w Eksploratorze
2. **Kliknij prawym** na `install_windows.bat`
3. Wybierz **"Uruchom jako administrator"**
4. Poczekaj na zakończenie instalacji

**Opcja B - Ręczna:**
1. Uruchom **Command Prompt jako Administrator**
2. Przejdź do folderu: `cd C:\TibiBot`
3. Wykonaj: `pip install psutil pynput`

## 🚀 KROK 4: URUCHAMIANIE BOTA

1. **Uruchom grę** Tibia Souls of Elysium
2. **Otwórz Command Prompt jako Administrator**
3. Przejdź do folderu: `cd C:\TibiBot`
4. Uruchom: `python main.py`

## ⚙️ KROK 5: KONFIGURACJA

1. **Kliknij "Attach to Game"** - bot znajdzie proces automatycznie
2. **Ustaw próg HP** (np. 50% = użyje klawisza gdy HP spadnie do 50%)
3. **Ustaw klawisz HP** (np. F1)
4. **Ustaw próg Mana** (np. 30%)  
5. **Ustaw klawisz Mana** (np. F2)
6. **Kliknij "Start Monitoring"**

## 🎯 JAK TO DZIAŁA

- Bot skanuje pamięć gry i odczytuje aktualne HP/MP
- Gdy HP spadnie poniżej progu → automatycznie naciśnie klawisz HP
- Gdy Mana spadnie poniżej progu → automatycznie naciśnie klawisz Mana
- **Działa nawet gdy gra jest zminimalizowana!**

## 🛡️ UPRAWNIENIA ADMINISTRATORA

**Dlaczego potrzebne?**
- Bot musi czytać pamięć procesu gry
- Windows wymaga uprawnień administratora dla dostępu do pamięci
- Bez tego bot nie będzie działał

## 🔧 ROZWIĄZYWANIE PROBLEMÓW

### "ModuleNotFoundError: No module named 'psutil'"
```bash
pip install psutil pynput
```

### "Failed to attach to process"
- Uruchom jako Administrator
- Sprawdź czy gra jest włączona
- Sprawdź czy proces ma właściwą nazwę w config.ini

### Bot nie reaguje na HP/MP
- Poczekaj 10-30 sekund (bot szuka adresów w pamięci)  
- Spróbuj ponownie "Attach to Game"
- Sprawdź logi w aplikacji

### Błąd uprawnień
- ZAWSZE uruchamiaj jako Administrator
- Wyłącz antywirus tymczasowo (może blokować dostęp do pamięci)

## ⚖️ LEGALNE OSTRZEŻENIA

- **Używaj TYLKO na prywatnych serwerach gdzie boty są dozwolone**
- **NIE używaj na oficjalnych serverach Tibii (grozi ban!)**
- **Sprawdź regulamin serwera przed użyciem**
- **Autor nie ponosi odpowiedzialności za konsekwencje**

## 📁 STRUKTURA PLIKÓW
```
C:\TibiBot\
├── main.py              # Główny plik
├── gui.py               # Interfejs graficzny
├── game_monitor.py      # Monitor HP/MP
├── memory_scanner.py    # Skanowanie pamięci
├── key_simulator.py     # Symulacja klawiszy
├── config_manager.py    # Konfiguracja
├── utils.py             # Funkcje pomocnicze
├── install_windows.bat  # Instalator
└── config.ini           # Ustawienia
```

## 🎮 PRZYKŁAD UŻYCIA

1. Uruchom Tibia Souls of Elysium
2. Uruchom bota jako Administrator
3. Attach to Game → "Successfully attached to process"
4. Start Monitoring → "Monitoring started"  
5. Teraz bot automatycznie używa F1 gdy HP < 50% i F2 gdy Mana < 30%

**Gotowe! Bot pracuje w tle i automatycznie heal'uje! 🎉**