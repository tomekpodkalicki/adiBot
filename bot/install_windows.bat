@echo off
echo Installing required Python packages for Tibi Bot...
echo.

pip install psutil>=5.9.0
pip install pynput>=1.7.6

echo.
echo Installation complete!
echo To run the bot, execute: python main.py
pause