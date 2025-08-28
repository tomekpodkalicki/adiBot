# Tibia HP/MP Monitor Bot

## Project Overview
Aplikacja desktopowa w Pythonie do monitorowania HP i many w grze Tibia Souls of Elysium. Automatycznie używa klawiszy funkcyjnych gdy wartości spadną poniżej określonych progów.

## User Preferences
- Język komunikacji: Polski
- Funkcjonalność: Monitor HP/MP z automatycznym użyciem klawiszy F1-F12
- Wymaganie: Działanie również gdy klient gry jest zminimalizowany

## Project Architecture
- **GUI**: Tkinter dla interfejsu użytkownika
- **Screen Capture**: PIL/Pillow do przechwytywania ekranu
- **OCR**: pytesseract do odczytywania tekstu z obrazów
- **Keyboard Control**: pynput do symulacji naciśnięć klawiszy
- **Memory Reading**: pymem do czytania z pamięci procesu (opcjonalnie)

## Features
1. Monitorowanie HP/MP poprzez:
   - Analiza screenshotów (podstawowa metoda)
   - Czytanie z pamięci gry (zaawansowane)
   - Przechwytywanie okna w tle
2. Konfigurowalne progi (% HP/MP)
3. Przypisywalne klawisze funkcyjne
4. Działanie w tle (gdy gra zminimalizowana)
5. Logi aktywności

## Recent Changes
- 2025-01-28: Inicjalizacja projektu
- 2025-01-28: Stworzono kompletną aplikację Windows 11 z GUI
- 2025-01-28: Implementowano skanowanie pamięci do monitorowania HP/MP
- 2025-01-28: Dodano symulację klawiszy z pynput
- 2025-01-28: Naprawiono kompatybilność z Windows API
- 2025-01-28: Stworzono instrukcje instalacji i README
- 2025-01-28: **PRZEŁOM**: Zaimplementowano profesjonalne techniki z TibiaBotNG i ElfBot
- 2025-01-28: **ROZWIĄZANIE**: Bot używa globalnego wskaźnika g_game zamiast skanowania tekstu
- 2025-01-28: Dodano obejście ASLR i profesjonalną walidację struktur pamięci
- 2025-01-28: Utworzono `main_professional.py` z kompletnym GUI do testów

## Instrukcje dla użytkownika Windows
1. Pobierz wszystkie pliki do folderu (np. C:\TibiBot\)
2. Uruchom install_windows.bat jako Administrator
3. Uruchom python main.py jako Administrator
4. Aplikacja wymaga uprawnień administratora do czytania pamięci gry