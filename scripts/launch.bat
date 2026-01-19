@echo off
REM Disk Analyzer Launcher Script for Windows
REM Creates a virtual environment, installs dependencies, and launches the GUI

echo Disk Analyzer
echo =================

REM Get the directory where this script is located
set SCRIPT_DIR=%~dp0
set PROJECT_DIR=%SCRIPT_DIR%..
set VENV_DIR=%PROJECT_DIR%\.venv

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed.
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist "%VENV_DIR%" (
    echo Creating virtual environment...
    python -m venv "%VENV_DIR%"
)

REM Activate virtual environment
call "%VENV_DIR%\Scripts\activate.bat"

REM Install PyQt6 if not installed in venv
python -c "import PyQt6" >nul 2>&1
if errorlevel 1 (
    echo Installing PyQt6...
    pip install --upgrade pip
    pip install PyQt6
    echo PyQt6 installed successfully.
) else (
    echo PyQt6 is already installed.
)

REM Launch the GUI
echo Launching Disk Analyzer...
cd "%PROJECT_DIR%\src"
python gui.py
