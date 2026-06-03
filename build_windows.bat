@echo off
setlocal

where py >nul 2>nul
if %errorlevel%==0 (
  py -m pip install -r requirements.txt
  py -m pip install pyinstaller
  py -m PyInstaller --noconfirm --windowed --onefile --name BabyNarutoDesktopPet --add-data "assets;assets" app.py
  goto :done
)

python -m pip install -r requirements.txt
python -m pip install pyinstaller
python -m PyInstaller --noconfirm --windowed --onefile --name BabyNarutoDesktopPet --add-data "assets;assets" app.py

:done
echo.
echo Build complete. Check dist\BabyNarutoDesktopPet.exe
pause
