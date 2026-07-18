@echo off
setlocal
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo Python was not found. Please install Python 3.12 from https://www.python.org/downloads/
  pause
  exit /b 1
)
python -m pip install --upgrade pip
python -m pip install -r requirements.txt pyinstaller
python -m PyInstaller --onefile --windowed --name "OutfitPresentationGenerator" main.py
if exist dist\OutfitPresentationGenerator.exe (
  echo.
  echo Executable created successfully at dist\OutfitPresentationGenerator.exe
) else (
  echo.
  echo Build failed. Please check the output above.
)
pause
endlocal
