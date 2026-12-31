@echo off
pip install pyinstaller pillow
pyinstaller --onefile --name "PixelTerminal-BX" PixelTerminal-BX.py
echo Built dist\PixelTerminal-BX.exe ready for Windows & Microsoft Store!
pause
