# 🔧 SZYBKIE ROZWIĄZANIE - "Game process not found"

## Problem
Bot nie może znaleźć procesu gry Tibia Souls of Elysium.

## ⚡ ROZWIĄZANIE KROK PO KROK

### KROK 1: Znajdź nazwę procesu gry

1. **Uruchom grę** Tibia Souls of Elysium
2. **Naciśnij Ctrl+Shift+Esc** (otwórz Task Manager)
3. **Kliknij "More details"** jeśli potrzeba
4. **Znajdź proces gry** w liście (poszukaj czegoś z "Tibia", "Souls", "Elysium")
5. **Zanotuj DOKŁADNĄ nazwę** (np. `TibiaClient.exe`, `SoulsOfElysium.exe`, itp.)

### KROK 2: Ustaw nazwę w bocie

**Opcja A - Przez GUI:**
1. W bocie kliknij przycisk **"Set Process Name"**  
2. Wpisz dokładną nazwę z Task Managera
3. Kliknij OK

**Opcja B - Przez plik config.ini:**
1. Otwórz plik `config.ini` w Notatniku
2. Znajdź linię: `process_name = client.exe`
3. Zmień na: `process_name = TWOJA_NAZWA.exe`
4. Zapisz plik

### KROK 3: Testuj połączenie
1. Kliknij **"Attach to Game"**
2. Sprawdź logi - powinieneś zobaczyć: "Found game process: XXX"

## 🎯 NAJCZĘSTSZE NAZWY PROCESÓW

Twoja gra może mieć nazwę:
- `TibiaClient.exe`
- `client.exe`
- `tibia.exe`
- `SoulsOfElysium.exe`
- `TibiaSouls.exe`
- `game.exe`
- `launcher.exe`

## 📋 JEŚLI NADAL NIE DZIAŁA

1. **Upewnij się że gra jest uruchomiona**
2. **Sprawdź czy bot ma uprawnienia Administratora**
3. **Sprawdź logi bota** - pokaże listę wszystkich procesów
4. **Wyłącz antywirus tymczasowo** (może blokować dostęp do procesów)

## 🔍 DEBUG MODE

Nowa wersja bota automatycznie pokazuje wszystkie procesy w logach gdy nie może znaleźć gry. Sprawdź logi i znajdź swoją grę na liście!

## ✅ SPRAWDZENIE CZY DZIAŁA

Po poprawnym połączeniu zobaczysz:
```
[15:19:45] Found game process: otclient_gl-1756193085.exe (PID: 17080)
[15:19:45] Attached to process ID: 17080  
[15:19:46] Searching for HP/Mana patterns...
[15:19:46] Found X HP and Y Mana patterns
```

## 🔍 JEŚLI POKAZUJE "Found 0 HP and 0 Mana patterns"

**OTClient przechowuje HP/Mana w inny sposób niż standardowe klienty. Rozwiązanie:**

### KROK 1: Aktywuj Dynamic Detection
1. Bot automatycznie przełącza się w tryb "dynamic detection"
2. Zobaczysz: `"Dynamic detection active - use HP/Mana potions or take damage!"`

### KROK 2: Pomóż botowi znaleźć HP/Mana
1. **W grze użyj potion HP** (lub pozwól potworem zadać damage)
2. **Poczekaj 5 sekund**
3. **Użyj potion Mana** 
4. **Poczekaj 5 sekund**
5. **Powtórz kilka razy**

### KROK 3: Bot uczy się lokalizacji HP/Mana
Bot monitoruje zmiany w pamięci i automatycznie znajdzie gdzie OTClient przechowuje Twoje HP/Mana!

## 📊 ALTERNATYWNE ROZWIĄZANIE

Jeśli dynamic detection nie działa:
1. **Kliknij "Set Process Name"**
2. **Wpisz dokładnie:** `otclient_gl-1756193085.exe`
3. **Restart bota** i spróbuj ponownie

**Bot został specjalnie dostosowany do OTClient i powinien działać!** 🎉